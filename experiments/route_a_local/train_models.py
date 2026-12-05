"""Six protocol models. Model-facing inputs end with the current physical state."""
import math
import torch
from torch import nn
from torch.nn import functional as F


NAMES = ("tied_exact", "tied_perturbed", "tied_xavier", "transformer_raw",
         "transformer_pair", "transformer_prepared")
SMALL = "transformer_prepared_small"


def pair(x):
    return torch.cat((x[:, 1:], x[:, :-1]), dim=-1)


def prepare(x):
    p = pair(x)
    energy = (p.square().sum(-1, keepdim=True)
              + .8 * (p[..., :4] * p[..., 4:]).sum(-1, keepdim=True))
    shift = lambda z: F.pad(z[:, :-1], (0, 0, 1, 0))
    return torch.cat((p, shift(p), F.pad(x[:, 2:], (0, 0, 1, 0)), energy,
                      shift(energy), torch.ones_like(energy)), dim=-1)


def mask_logits(scores):
    n = scores.shape[-1]
    causal = torch.ones(n, n, device=scores.device, dtype=torch.bool).triu(1)
    return scores.masked_fill(causal, -torch.inf)


class Tied(nn.Module):
    def __init__(self, name):
        super().__init__()
        self.q = nn.Linear(9, 9, bias=False)
        self.kminus = nn.Linear(10, 9, bias=False)
        self.kplus = nn.Linear(10, 9, bias=False)
        self.vminus = nn.Linear(4, 4, bias=False)
        self.vplus = nn.Linear(4, 4, bias=False)
        with torch.no_grad():
            if name == "tied_xavier":
                for p in self.parameters():
                    nn.init.xavier_uniform_(p)
                return
            ident = torch.eye(4)
            g = torch.cat((torch.cat((ident, .4 * ident), 1),
                           torch.cat((.4 * ident, ident), 1)))
            root = torch.linalg.cholesky(g).T
            for p in self.parameters():
                p.zero_()
            self.q.weight[:8, :8].copy_(root)
            self.q.weight[8, 8] = 1
            for k in (self.kminus, self.kplus):
                k.weight[:8, :8].copy_(root)
                k.weight[8, 8] = -1
            self.vplus.weight.copy_(ident)
            self.vminus.weight.copy_(-ident)
            if name == "tied_perturbed":
                theta = nn.utils.parameters_to_vector(self.parameters())
                delta = torch.randn_like(theta)
                nn.utils.vector_to_parameters(theta + delta * (.1 * theta.norm() / delta.norm()), self.parameters())

    def logits(self, f):
        q = self.q(torch.cat((f[..., :8], f[..., 22:23]), -1))
        km = self.kminus(torch.cat((f[..., :8], f[..., 20:21], f[..., 22:23]), -1))
        kp = self.kplus(torch.cat((f[..., 8:16], f[..., 21:23]), -1))
        kp = F.pad(kp[:, 1:], (0, 0, 1, 0))
        return mask_logits(q @ km.transpose(1, 2)), mask_logits(q @ kp.transpose(1, 2))

    def weights(self, f):
        lm, lp = self.logits(f)
        return lm.softmax(-1), lp.softmax(-1), lm, lp

    def layer(self, v, f, minus_weights, plus_weights):
        positive = F.pad(self.vplus(f[:, 1:, 16:20]), (0, 0, 1, 0))
        return v + minus_weights @ self.vminus(v) + plus_weights @ positive

    def forward_prepared(self, f):
        wm, wp, _, _ = self.weights(f)
        v = torch.zeros_like(f[..., 16:20])
        positive = wp @ F.pad(self.vplus(f[:, 1:, 16:20]), (0, 0, 1, 0))
        for _ in range(4):
            v = v + wm @ self.vminus(v) + positive
        return v

    def forward(self, x):
        return self.forward_prepared(prepare(x))


class Block(nn.Module):
    def __init__(self, width, heads):
        super().__init__()
        self.heads = heads
        self.ln1 = nn.LayerNorm(width)
        self.ln2 = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, 3 * width)
        self.out = nn.Linear(width, width)
        self.ff = nn.Sequential(nn.Linear(width, 4 * width), nn.GELU(), nn.Linear(4 * width, width))

    def forward(self, h):
        b, t, w = h.shape
        q, k, v = self.qkv(self.ln1(h)).reshape(b, t, 3, self.heads, w // self.heads).permute(2, 0, 3, 1, 4).unbind(0)
        scores = mask_logits((q @ k.transpose(-1, -2)) / math.sqrt(w // self.heads))
        attended = (scores.softmax(-1) @ v).transpose(1, 2).reshape(b, t, w)
        h = h + self.out(attended)
        return h + self.ff(self.ln2(h))


def mac_count(name, t=32, width=64, layers=4):
    """Dense matmul MACs for executed forwards; nonlinear/elementwise work excluded."""
    if name.startswith("tied"):
        return (t * (9*9 + 2*10*9) + (t-1)*16 + 2*t*t*9 + t*t*4
                + 4*(t*16 + t*t*4))
    dim = {"transformer_raw": 4, "transformer_pair": 8}.get(name, 23)
    n = t + int(name == "transformer_raw")
    return n*width*(dim + 4) + layers*(12*n*width*width + 2*n*n*width)


def chosen_small():
    target = mac_count("tied_exact")
    def cost(spec):
        w, n = spec
        params = 23*w + w + n*(12*w*w + 13*w) + 2*w + 4*w + 4
        return abs(math.log(mac_count(SMALL, width=w, layers=n)/target)), params, n, w
    return min(((w, n) for w in (8, 16, 32, 64) for n in (1, 2, 4, 8)), key=cost)


class Transformer(nn.Module):
    def __init__(self, name):
        super().__init__()
        self.name = name
        width, layers = chosen_small() if name == SMALL else (64, 4)
        heads = 2 if name == SMALL else 4
        self.embed = nn.Linear({"transformer_raw": 4, "transformer_pair": 8}.get(name, 23), width)
        self.blocks = nn.Sequential(*(Block(width, heads) for _ in range(layers)))
        self.final = nn.LayerNorm(width)
        self.output = nn.Linear(width, 4)
        angles = torch.arange(130)[:, None] * torch.exp(-math.log(10000.) * torch.arange(0, width, 2) / width)
        self.register_buffer("position", torch.stack((angles.sin(), angles.cos()), -1).flatten(1))
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                nn.init.zeros_(module.bias)

    def forward_prepared(self, features):
        h = self.embed(features) + self.position[:features.size(1)]
        return self.output(self.final(self.blocks(h)))

    def forward(self, x):
        if self.name == "transformer_raw":
            return self.forward_prepared(x)[:, 1:]
        return self.forward_prepared(pair(x) if self.name == "transformer_pair" else prepare(x))


def make_model(name, seed):
    if name not in (*NAMES, SMALL):
        raise ValueError(name)
    torch.manual_seed(seed)
    return Tied(name) if name.startswith("tied") else Transformer(name)

"""Tied two-head residual Transformer, matched softmax at initialization."""
import torch
from torch import nn
from torch.nn import functional as F


def prepare(x, L, query=None):
    """Exact algebraic shortcut for the frozen raw front end, for training.
    Input is x[:, 0:T+1]. Even at the last query, x_T is the previous label.
    """
    z = torch.cat([x[:, 1:], x[:, :-1]], dim=-1)
    if query is not None:
        z[:, -1] = query
    w = z @ L.T
    ell = w.square().sum(dim=-1, keepdim=True)
    return (w, ell, shift(w), shift(ell), shift(x[:, 2:], pad_only=True))


def shift(a, pad_only=False):
    return F.pad(a if pad_only else a[:, :-1], (0, 0, 1, 0))


class CKDTransformer(nn.Module):
    """Two heads share projections, but use different key and value slots.
    Six copies share the same parameters. The readout slot is the only
    changing state, so computing the two attention maps once is exact.
    """
    def __init__(self, d, depth=6):
        super().__init__()
        self.depth = depth
        size = 2*d + 1
        self.Q = nn.Parameter(torch.eye(size))
        self.K = nn.Parameter(torch.eye(size))
        self.gains = nn.Parameter(torch.ones(2))
        self.register_buffer("future", torch.ones(100, 100, dtype=torch.bool).triu(1),
                             persistent=False)

    def forward(self, fields, *, source=False, trace=False):
        w, ell, previous, old_ell, labels = fields
        length = w.size(1)
        q = torch.cat((w, torch.ones_like(ell)), -1) @ self.Q
        # Unscaled dot products: equivalent to absorbing sqrt(d_k) into Q.
        def weights(key):
            logits = q @ (key @ self.K).transpose(-1, -2)
            logits = logits.masked_fill(self.future[:length, :length], -torch.inf)
            return logits.exp() if source else logits.softmax(dim=-1)
        P = weights(torch.cat((w, -ell), -1))
        R = weights(torch.cat((previous, -old_ell), -1))
        target = self.gains[1] * (R @ labels)
        v = torch.zeros_like(target)
        path = [v] if trace else None
        for _ in range(self.depth):
            v = v + (target - self.gains[0] * (P @ v))
            if trace:
                path.append(v)
        return torch.stack(path) if trace else v

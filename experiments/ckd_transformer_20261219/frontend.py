"""Fixed-window, two-block causal front end for second-order CKD.

Inputs x_0,...,x_T are observations. Only x_1,...,x_T define prediction
positions. No system coefficients or future targets are inputs. Both blocks
write to reserved zero channels and leave the other channels unchanged.
"""
import torch
from torch import Tensor, nn
from torch.nn import functional as F


def _gate(a: Tensor, b: Tensor) -> Tensor:
    """A pair of SwiGLU channels with opposite gates and signed output."""
    return F.silu(a) * b - F.silu(-a) * b


class RawFrontend(nn.Module):
    """Two heads per block, fixed position width cap+1, no fitted parameters.

    For position i (starting at zero), the first head scores i-1 with
    log(i+2) and all other visible positions with 0. The second head is
    uniform over the prefix. For i>=1, twice the first output minus the
    second equals the preceding value. Position zero is masked out after
    the first shift. The logits use unscaled dot products, or equivalently
    a query projection scaled by sqrt(cap+1) with standard scaled attention.
    """

    def __init__(self, d: int, cap: int = 100):
        super().__init__()
        if d < 1 or cap < 1:
            raise ValueError("d and cap must be positive")
        self.d = d
        self.cap = cap
        # Integer position indices encode the one-hot rows implicitly.
        self.register_buffer("pos", torch.arange(cap + 1), persistent=False)

    def forward(self, x: Tensor, L: Tensor, query: Tensor | None = None):
        """x [B,T+1,d], L [2d,2d] with G=L.T@L, optional query [B,2d].

        For t=1,...,T return w_t, ||w_t||^2, w_{t-1}, ||w_{t-1}||^2,
        y_{t-1}. The t=1 shifted key and label are zero. An external query
        replaces only z_T, retaining x_T as the observed label when T>=2.
        """
        d = self.d
        if x.ndim != 3 or x.size(2) != d or not 2 <= x.size(1) <= self.cap + 1:
            raise ValueError(f"expected [B,T+1,{d}] with 1<=T<={self.cap}")
        if L.shape != (2*d, 2*d):
            raise ValueError("L must have shape [2d,2d]")
        if query is not None and query.shape != (x.size(0), 2*d):
            raise ValueError("query must have shape [B,2d]")

        i = self.pos[:x.size(1), None]
        future = i.T > i
        # Absolute one-hot Q and K projections reduce to a table lookup.
        # Both attention maps are fixed across the batch and both blocks.
        logits = (i.T == i - 1) * (i + 2).to(x).log()
        focused = logits.masked_fill(future, -torch.inf).softmax(-1)
        mean = torch.zeros_like(logits).masked_fill(future, -torch.inf).softmax(-1)

        def previous(v):
            return 2 * (focused @ v) - mean @ v

        # Block 1. The last position may carry a separate (query, flag).
        local = torch.cat((x, previous(x)), dim=-1) @ L.T
        live = (i > 0).to(x)
        if query is None:
            w = _gate(live, local)
        else:
            flag = (i == x.size(1)-1).to(x)
            external = flag * query[:, None, :]
            w = _gate(live - flag, local) + _gate(torch.ones_like(live), external @ L.T)
        shifted_y = _gate((i >= 2).to(x), x)

        # Block 2. Copy the history key and compute both squared norms.
        old_w = previous(w)
        norm2 = _gate(w, w).sum(-1, keepdim=True)
        old_norm2 = _gate(old_w, old_w).sum(-1, keepdim=True)
        return tuple(v[:, 1:] for v in (w, norm2, old_w, old_norm2, shifted_y))

"""Prefix-local interventions and separate FP64 matched-boundary CKD references."""
import numpy as np
import torch


def permutation_maps(nq, nd, t, seed):
    # Applying the same map to all nine conditions preserves a direction's pairing.
    rng = np.random.default_rng(np.random.SeedSequence([seed, t]))
    return rng.random((nq, nd, t)).argsort(axis=-1).astype(np.uint16)


def variant(features, d, operation, maps=None):
    out = features.clone()
    current, lag = 5*d, 5*d+1
    if operation == "lambda_zero":
        out[:, :, current] = 0
    elif operation in ("lambda_permute", "lambda_roundtrip"):
        if maps is None or tuple(maps.shape) != tuple(features.shape[:2]):
            raise ValueError("each evaluated prefix requires a matching map")
        out[:, :, current] = features[:, :, current].gather(1, maps)
        if operation == "lambda_roundtrip":
            out[:, :, current] = out[:, :, current].gather(1, maps.argsort(1))
    elif operation == "shifted_zero":
        out[:, :, 2*d:5*d] = 0
        out[:, :, lag] = 0
        return out
    elif operation == "intact":
        return out
    else:
        raise ValueError(operation)
    # The shifted self-kernel equals the modified self-kernel at the previous position.
    out[:, 0, lag] = 0
    out[:, 1:, lag] = out[:, :-1, current]
    return out


def masked_softmax(logits):
    mask = torch.ones_like(logits, dtype=torch.bool).tril()
    masked = logits.masked_fill(~mask, -torch.inf)
    return masked.softmax(-1), masked.logsumexp(-1)


def references(features, d, tau=.4):
    """Return two (positive, negative) heads; FP64 using raw lag pairs and G."""
    f = features.double()
    p, shift = f[:, :, :2*d], f[:, :, 2*d:4*d]
    gp = torch.cat([p[:, :, :d]+tau*p[:, :, d:], p[:, :, d:]+tau*p[:, :, :d]], -1)
    score = gp @ p.transpose(1,2) - f[:,None,:,5*d]
    minus, log_minus = masked_softmax(score)
    shifted_scores = gp @ shift.transpose(1,2) - f[:,None,:,5*d+1]
    boundary = score.diagonal(dim1=1, dim2=2)
    heads = {}
    for name, bos in (("matched",boundary),("hard_zero",torch.zeros_like(boundary))):
        positive = shifted_scores.clone()
        positive[:,:,0] = bos
        plus, log_plus = masked_softmax(positive)
        heads[name] = (minus, plus, log_minus, log_plus)
    return heads


def reference_step(v, features, minus, plus, d):
    return v + plus @ features[:,:,4*d:5*d].double() - minus @ v


def reference_rollout(features, heads, d, depth=4):
    v = torch.zeros_like(features[:,:,:d], dtype=torch.float64)
    for _ in range(depth):
        v = reference_step(v, features, *heads[:2], d)
    return v


def evaluate_prefix(model, model_name, observed, maps, op, prepare, depth=4):
    """Only last position is scored. observed is exactly x0..xt. Record true head masses."""
    d = observed.shape[-1]
    features = variant(prepare(observed), d, op, maps)
    analytic = references(features, d)
    values = {}
    for name,h in analytic.items():
        values["analytic_" + name] = reference_rollout(features, h, d, depth)[:,-1]
        values[name + "_logZ"] = torch.stack([h[2][:,-1],h[3][:,-1]], -1)
    if model_name.startswith("tied_"):
        wm, wp, lm, lp = model.weights(features)
        values["model_logZ"] = torch.stack([lm[:,-1].logsumexp(-1),lp[:,-1].logsumexp(-1)],-1)
        # Exact/reference layer on the learned model's old v; comparison uses identical old v.
        v = torch.zeros_like(observed[:,1:])
        old, learned, matched, wrong = [], [], [], []
        for _ in range(depth):
            old.append(v[:,-1])
            matched.append(reference_step(v.double(), features, *analytic["matched"][:2], d)[:,-1])
            wrong.append(reference_step(v.double(), features, *analytic["hard_zero"][:2], d)[:,-1])
            v = model.layer(v, features, wm, wp)
            learned.append(v[:,-1])
        values.update(model=v[:,-1], old_v=torch.stack(old,1),
                      model_next_v=torch.stack(learned,1), matched_next_v=torch.stack(matched,1),
                      hard_zero_next_v=torch.stack(wrong,1))
    else:
        values["model"] = model.forward_prepared(features)[:,-1]
    return {k:v.detach().cpu().numpy() for k,v in values.items()}

"""Run with python -m unittest -v test_frontend from this directory."""
import unittest

import torch
from frontend import RawFrontend


def direct(x, L, query):
    z = torch.cat((x[:, 1:], x[:, :-1]), dim=-1)
    if query is not None:
        z = torch.cat((z[:, :-1], query[:, None, :]), dim=1)
    w = z @ L.T
    old = torch.cat((torch.zeros_like(w[:, :1]), w[:, :-1]), dim=1)
    label = torch.cat((torch.zeros_like(x[:, :1]), x[:, 2:]), dim=1)
    return w, w.square().sum(-1, True), old, old.square().sum(-1, True), label


class FrontendTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.addClassCleanup(torch.set_num_threads, torch.get_num_threads())
        torch.set_num_threads(1)

    def setUp(self):
        self.rng = torch.Generator().manual_seed(20261219)

    def sample(self, *shape):
        return torch.randn(*shape, generator=self.rng, dtype=torch.float64)

    def test_fields_and_denominators(self):
        for d in [2, 4, 8]:
            model = RawFrontend(d).double()
            self.assertEqual(sum(p.numel() for p in model.parameters()), 0)
            L = torch.eye(2*d, dtype=torch.float64) + .03*self.sample(2*d, 2*d)
            for T in [1, 2, 7, 99, 100]:
                x = self.sample(4, T+1, d)
                for q in [None, self.sample(4, 2*d)]:
                    fields = model(x, L, q)
                    for got, ref in zip(fields, direct(x, L, q)):
                        torch.testing.assert_close(got, ref, atol=1e-12, rtol=1e-12)
                    w, r, old, ro, _ = fields

                    def denominator(k, n):
                        logits = w @ k.transpose(-2, -1) - n.transpose(-2, -1)
                        return logits.exp().tril().sum(-1)

                    torch.testing.assert_close(denominator(w, r), denominator(old, ro),
                                               atol=1e-12, rtol=1e-12)

    def test_causality_and_query_change(self):
        x = self.sample(3, 101, 2)
        L = self.sample(4, 4)
        model = RawFrontend(2).double()
        ref = model(x, L)
        perturbed = x.clone()
        perturbed[:, 68:] *= -9
        after = model(perturbed, L, self.sample(3, 4))
        for a, b in zip(ref, after):
            torch.testing.assert_close(a[:, :67], b[:, :67], rtol=0, atol=0)
        changed = model(x, L, self.sample(3, 4))
        for a, b in zip(ref[2:], changed[2:]):
            torch.testing.assert_close(a, b, rtol=1e-12, atol=1e-12)
        torch.testing.assert_close(changed[-1][:, -1], x[:, -1])
        self.assertTrue(torch.equal(changed[-1][:, 0], torch.zeros_like(x[:, 0])))

    def test_gradients(self):
        model = RawFrontend(2, cap=4).double()
        args = (self.sample(3, 5, 2), self.sample(4, 4), self.sample(3, 4))
        args = tuple(a.requires_grad_() for a in args)
        weights = [self.sample(*v.shape) for v in direct(*args)]

        def gradients(fn):
            total = sum((u*r).sum() for u, r in zip(fn(*args), weights))
            return torch.autograd.grad(total, args)

        for got, ref in zip(gradients(model), gradients(direct)):
            torch.testing.assert_close(got, ref, atol=1e-11, rtol=1e-11)

    def test_float32_and_length_limit(self):
        model = RawFrontend(2, cap=100)
        args = (self.sample(5, 101, 2).float(), torch.eye(4), self.sample(5, 4).float())
        for got, ref in zip(model(*args), direct(*args)):
            torch.testing.assert_close(got, ref, atol=1e-5, rtol=1e-5)
        with self.assertRaises(ValueError):
            model(self.sample(1, 102, 2), torch.eye(4))


if __name__ == "__main__":
    unittest.main()

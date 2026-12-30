"""Masked graph autoencoder: predict what an entity is from its neighbours only.

One relation-aware message-passing layer: neighbour class embeddings are averaged separately for each
(action, direction), then decoded into the hidden node's class. A high loss means "this behaviour does not
fit what this thing claims to be".
"""
import numpy as np
import torch
from torch import nn

from .events import ACTIONS
from .graph import Graph

RELATIONS = 2 * len(ACTIONS)


class Encoder:
    def __init__(self, graphs: list[Graph]):
        self.vocabulary = {c: i + 1 for i, c in enumerate(sorted({c for g in graphs for c in g.classes}))}
        self.size = len(self.vocabulary) + 1  # 0 is "never seen in training"

    def tensors(self, g: Graph) -> tuple[torch.Tensor, torch.Tensor]:
        """(neighbourhood matrix [nodes, RELATIONS * vocabulary], true class per node)."""
        ids = [self.vocabulary.get(c, 0) for c in g.classes]
        x = torch.zeros(len(g.nodes), RELATIONS, self.size)
        for s, a, t, _ in g.edges:
            x[s, a, ids[t]] += 1
            x[t, a + len(ACTIONS), ids[s]] += 1
        degree = x.sum(-1, keepdim=True)
        x = torch.cat([x / degree.clamp(min=1), torch.log1p(degree)], dim=-1)
        return x.flatten(1), torch.tensor(ids)


class Autoencoder(nn.Module):
    def __init__(self, vocabulary: int, hidden: int = 16):
        super().__init__()
        self.message = nn.Parameter(torch.randn(RELATIONS, vocabulary + 1, hidden) * 0.1)
        self.decode = nn.Sequential(nn.ReLU(), nn.Linear(RELATIONS * hidden, 64), nn.ReLU(),
                                    nn.Linear(64, vocabulary))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x.view(len(x), RELATIONS, -1)
        return self.decode(torch.einsum("nrv,rvh->nrh", x, self.message).flatten(1))


def train(graphs: list[Graph], encoder: Encoder, seed: int, epochs: int = 30) -> Autoencoder:
    torch.manual_seed(seed)
    model = Autoencoder(encoder.size)
    optimiser = torch.optim.Adam(model.parameters(), lr=0.01, weight_decay=1e-4)
    data = [encoder.tensors(g) for g in graphs]
    x, y = torch.cat([d[0] for d in data]), torch.cat([d[1] for d in data])
    for _ in range(epochs):
        for batch in torch.randperm(len(x)).split(256):
            optimiser.zero_grad()
            nn.functional.cross_entropy(model(x[batch]), y[batch]).backward()
            optimiser.step()
    return model.eval()


def losses(model: Autoencoder, encoder: Encoder, g: Graph) -> np.ndarray:
    x, y = encoder.tensors(g)
    with torch.no_grad():
        return nn.functional.cross_entropy(model(x), y, reduction="none").numpy()

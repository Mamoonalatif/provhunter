"""Scorers, the conformal threshold and attack-subgraph extraction."""
import math

import networkx as nx
import numpy as np
from sklearn.ensemble import IsolationForest

from .events import ACTIONS
from .graph import Graph, Rarity
from .model import Encoder, losses, train

METHODS = ("baseline: rarity count", "baseline: isolation forest", "gnn", "gnn x rarity (ProvHunter)",
           "ablation: rarity without time decay")


def node_features(g: Graph, rarity: Rarity) -> np.ndarray:
    seen = np.zeros(len(g.nodes))
    degree = np.zeros((len(g.nodes), 2 * len(ACTIONS)))
    for s, a, t, _ in g.edges:
        degree[s, a] += 1
        degree[t, a + len(ACTIONS)] += 1
    for (actor, _, obj), count in rarity.counts.items():
        for i, c in enumerate(g.classes):
            if c in (actor, obj):
                seen[i] += count
    return np.column_stack([np.log1p(degree), np.log1p(seen)])


def fit_scorers(graphs: list[Graph], seed: int, epochs: int = 30) -> dict:
    """{method: graph -> one anomaly score per node}; trained on benign graphs only."""
    encoder, rarity, flat = Encoder(graphs), Rarity(graphs), Rarity(graphs, half_life=None)
    model = train(graphs, encoder, seed, epochs)
    forest = IsolationForest(n_estimators=100, random_state=seed).fit(
        np.vstack([node_features(g, rarity) for g in graphs]))
    return {
        "baseline: rarity count": rarity.nodes,
        "baseline: isolation forest": lambda g: -forest.score_samples(node_features(g, rarity)),
        "gnn": lambda g: losses(model, encoder, g),
        "gnn x rarity (ProvHunter)": lambda g: losses(model, encoder, g) * rarity.nodes(g),
        "ablation: rarity without time decay": lambda g: losses(model, encoder, g) * flat.nodes(g),
    }


def conformal_threshold(benign_scores: np.ndarray, alpha: float) -> float:
    """Split conformal: if new benign scores are exchangeable with these, P(score > t) <= alpha."""
    n = len(benign_scores)
    k = math.ceil((n + 1) * (1 - alpha))
    return math.inf if k > n else float(np.sort(benign_scores)[k - 1])


def extract(g: Graph, scores: np.ndarray, threshold: float, edge_cost: float = 0.3) -> list[int]:
    """Greedy prize-collecting Steiner tree heuristic.

    Flagged nodes carry a prize (their score relative to the threshold). Starting at the biggest prize, keep
    connecting the node whose prize most exceeds the cost of the path to it.
    """
    prizes = {i: min(float(s / max(threshold, 1e-9)), 5.0) for i, s in enumerate(scores) if s > threshold}
    if not prizes:
        return []
    graph = nx.Graph()
    graph.add_nodes_from(range(len(g.nodes)))
    degree = np.zeros(len(g.nodes))
    for s, _, t, _ in g.edges:
        degree[s] += 1
        degree[t] += 1
    for s, _, t, _ in g.edges:  # passing through busy hubs (the user's shell) costs more
        graph.add_edge(s, t, cost=edge_cost * (1 + math.log1p(max(degree[s], degree[t])) / 3))
    tree = {max(prizes, key=prizes.get)}
    while True:
        distance, paths = nx.multi_source_dijkstra(graph, tree, weight="cost")
        gains = {i: p - distance[i] for i, p in prizes.items() if i not in tree and i in distance}
        if not gains or max(gains.values()) <= 0:
            return sorted(tree)
        tree.update(paths[max(gains, key=gains.get)])


def neighbourhood(g: Graph, scores: np.ndarray, threshold: float) -> list[int]:
    """Baseline extraction: every flagged node plus everything it touches."""
    flagged = {i for i, s in enumerate(scores) if s > threshold}
    out = set(flagged)
    for s, _, t, _ in g.edges:
        if s in flagged or t in flagged:
            out |= {s, t}
    return sorted(out)

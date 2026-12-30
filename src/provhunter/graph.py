"""One graph per host-day: entities are nodes, events are edges."""
from collections import Counter
from dataclasses import dataclass

import numpy as np

from .events import ACTIONS, Event, name_class


@dataclass
class Graph:
    nodes: list[str]  # entity ids
    names: list[str]  # readable names
    classes: list[str]
    edges: list[tuple[int, int, int, Event]]  # (source node, action, target node, event)


def build(events: list[Event]) -> Graph:
    index: dict[str, int] = {}
    nodes, names, classes, edges = [], [], [], []

    def node(entity: str, name: str, kind: str) -> int:
        if entity not in index:
            index[entity] = len(nodes)
            nodes.append(entity)
            names.append(name)
            classes.append(name_class(name, kind))
        return index[entity]

    for e in events:
        source = node(e.process, e.process_name, "process")
        edges.append((source, ACTIONS.index(e.action), node(e.object, e.object_name, e.object_type), e))
    return Graph(nodes, names, classes, edges)


class Rarity:
    """How surprising an (actor class, action, object class) triple is, favouring recent history."""

    def __init__(self, graphs: list[Graph], half_life: float | None = 5.0):
        latest = max(e.time for g in graphs for *_, e in g.edges)
        self.counts: Counter = Counter()
        for g in graphs:
            for s, a, t, e in g.edges:
                weight = 1.0 if half_life is None else 0.5 ** ((latest - e.time) / half_life)
                self.counts[(g.classes[s], a, g.classes[t])] += weight
        self.total = sum(self.counts.values())

    def edge(self, key: tuple) -> float:
        return float(-np.log((self.counts[key] + 0.5) / (self.total + 0.5 * len(self.counts))))

    def nodes(self, g: Graph) -> np.ndarray:
        """Rarity of the rarest event each entity takes part in."""
        out = np.zeros(len(g.nodes))
        for s, a, t, _ in g.edges:
            r = self.edge((g.classes[s], a, g.classes[t]))
            out[s], out[t] = max(out[s], r), max(out[t], r)
        return out

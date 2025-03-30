from __future__ import annotations
from typing import Any, Dict
import networkx as nx
from numpy.random import random
import numpy as np
import matplotlib.pyplot as plt

# I used ex3_part2.py for reference
class _Vertex:
    """A vertex in a music graph, used to represent a song.

    Instance Attributes:
        - item: The song name or unique ID.
        - neighbours: Dictionary mapping neighboring songs to similarity score (edge weight).

    Representation Invariants:
        - self not in self.neighbours
    """
    item: Any
    values: list
    neighbours: dict[_Vertex, float]

    def __init__(self, item: Any, values: list[float]) -> None:
        """Initialize a new song vertex."""
        self.item = item
        self.values = values
        self.neighbours = {}

    def add_edge(self, other: _Vertex, weight: float) -> None:
        """Add an edge with weight to another song vertex."""
        self.neighbours[other.item] = weight
        other.neighbours[self.item] = weight


    def degree(self) -> int:
        """Return the degree of this vertex (number of neighbors)."""
        return len(self.neighbours)

    def similarity_score(self, other: _Vertex) -> float:
        """Return the similarity score between this song and another song."""
        dot_product = np.dot(self.values, other.values)
        return dot_product


class MusicGraph:
    """A graph representing songs and their similarity relations.

    Vertices are songs, and edges represent similarity between songs.
    """
    _vertices: Dict[Any, _Vertex]

    def __init__(self) -> None:
        """Initialize an empty music graph."""
        self._vertices = {}

    def add_vertex(self, item: Any, values) -> None:
        """Add a song vertex to the graph.

        Do nothing if the song is already present.
        """
        if item not in self._vertices:
            self._vertices[item] = _Vertex(item, values)

    def add_edge(self, item1: Any, item2: Any, weight: float) -> None:
        """Add a weighted edge (similarity score) between two songs.

        Preconditions:
            - item1 != item2
        """
        if item1 in self._vertices and item2 in self._vertices:
            v1, v2 = self._vertices[item1], self._vertices[item2]
            v1.add_edge(v2, weight)
            v2.add_edge(v1, weight)
        else:
            raise ValueError("One or both songs not found in the graph.")

    def get_similarity_score(self, song1: Any, song2: Any) -> float:
        """Return the similarity score between two songs.

        Raise a ValueError if either song is not in the graph.
        """
        if song1 in self._vertices and song2 in self._vertices:
            return self._vertices[song1].similarity_score(self._vertices[song2])
        else:
            raise ValueError("One or both songs not found in graph.")

    def recommend_songs(self, song: Any, limit: int = 5) -> list[_Vertex]:
        """Recommend 5 songs similar to the given song.

        Returns a list of song titles sorted in descending order of similarity.
        """
        if song not in self._vertices:
            raise ValueError("Song not found in graph.")

        vertex = self._vertices[song]
        sorted_neighbors = sorted(vertex.neighbours.items(),
                              key=lambda x: (-vertex.neighbours[x[0]], x[0]))

        recommendations = [neighbor for neighbor, _ in sorted_neighbors if neighbor != song][:limit]
        return recommendations


    def to_networkx(self, max_vertices: int = 5000) -> nx.Graph:
        """Convert this graph to a NetworkX graph for visualization.

        max_vertices limits the number of nodes for large graphs.
        """
        graph_nx = nx.Graph()
        count = 0

        for vertex in self._vertices.values():
            if count >= max_vertices:
                break
            graph_nx.add_node(vertex.item)
            count += 1

            for neighbor, weight in vertex.neighbours.items():
                if graph_nx.number_of_nodes() >= max_vertices:
                    break
                if not graph_nx.has_edge(vertex.item, neighbor.item):
                    graph_nx.add_edge(vertex.item, neighbor.item, weight=weight)

        return graph_nx

    def show_graph(self, max_vertices: int = 5000) -> None:
        """Display the song similarity graph using NetworkX and Matplotlib."""
        nx_graph = self.to_networkx(max_vertices)

        plt.figure(figsize=(10, 6))
        nx.draw(nx_graph, with_labels=True, node_color="lightblue", edge_color="gray",
                node_size=3000, font_size=10)
        plt.show()

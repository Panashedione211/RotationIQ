"""
Similarity computation for RotationIQ.

This module provides basic utilities for comparing game-state vectors,
such as cosine similarity or Euclidean distance. In production you
may want to back this with pgvector, FAISS, or another ANN index.
"""

from math import sqrt
from typing import Iterable, List, Sequence, Tuple


Vector = Sequence[float]


def dot(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))


def l2_norm(a: Vector) -> float:
    return sqrt(sum(x * x for x in a))


def cosine_similarity(a: Vector, b: Vector) -> float:
    """
    Compute cosine similarity between two vectors.

    Returns 0.0 if either vector has zero norm.
    """
    na = l2_norm(a)
    nb = l2_norm(b)
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot(a, b) / (na * nb)


def pairwise_similarities(query: Vector, candidates: Iterable[Vector]) -> List[Tuple[int, float]]:
    """
    Compute cosine similarity between a query vector and a collection
    of candidate vectors.

    Returns a list of (index, similarity) tuples sorted by similarity
    in descending order.
    """
    sims: List[Tuple[int, float]] = []
    for idx, v in enumerate(candidates):
        sims.append((idx, cosine_similarity(query, v)))
    sims.sort(key=lambda x: x[1], reverse=True)
    return sims


"""
Vector construction for RotationIQ.

This module converts detected scenarios and their surrounding game
state into fixed-length numerical vectors suitable for similarity
search (e.g. pgvector, FAISS).
"""

from typing import Iterable, List, Sequence

from .scenario_detection import DetectedScenario


def build_state_vector(scenario: DetectedScenario) -> List[float]:
    """
    Convert a single detected scenario into a numeric feature vector.

    The exact schema is intentionally left undefined here; evolve it
    alongside the similarity and coaching layers.
    """
    # TODO: implement actual feature engineering.
    return []


def build_state_vectors(scenarios: Iterable[DetectedScenario]) -> List[List[float]]:
    """
    Convert a sequence of scenarios into a list of numeric vectors.
    """
    return [build_state_vector(s) for s in scenarios]


def normalize_vectors(vectors: Sequence[Sequence[float]]) -> List[List[float]]:
    """
    Optional normalization step (e.g. scaling, centering).

    Currently returns the vectors unchanged.
    """
    # TODO: add normalization / scaling as needed.
    return [list(v) for v in vectors]


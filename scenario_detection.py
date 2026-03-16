"""
Scenario detection for RotationIQ.

This module inspects parsed replay events and identifies moments
that match specific tactical situations (e.g. last-man back, defensive
corner, etc.).
"""

from typing import Dict, Iterable, List

from .replay_parser import ReplayEvent


DetectedScenario = Dict[str, object]


def detect_last_man_scenarios(events: Iterable[ReplayEvent]) -> List[DetectedScenario]:
    """
    Detect "last man" situations from a stream of replay events.

    The current implementation is a placeholder that returns an empty list.
    """
    # TODO: implement rule-based last-man detection.
    return []


def detect_defensive_corner_scenarios(events: Iterable[ReplayEvent]) -> List[DetectedScenario]:
    """
    Detect defensive corner decisions from a stream of replay events.

    The current implementation is a placeholder that returns an empty list.
    """
    # TODO: implement defensive corner detection.
    return []


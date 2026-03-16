import os
import random
from pathlib import Path
from typing import List, Optional
import requests

"""
Replay parsing utilities for RotationIQ.

This module is responsible for reading Rocket League `.replay` files
and converting them into a structured, Python-friendly representation
that downstream modules can consume.

Implementation is intentionally left minimal for now so we can evolve
the data model alongside the scenario detection and vector building.
"""

from pathlib import Path
from typing import Any, Dict, Iterable, List


ReplayEvent = Dict[str, Any]


def load_replay(path: Path) -> Iterable[ReplayEvent]:
    """
    Parse a single `.replay` file into a sequence of events.

    For the initial skeleton this function just returns an empty list.
    Plug in an actual parser (e.g. via `carball` or a custom solution)
    when ready.
    """
    # TODO: implement actual replay parsing.
    return []


def load_replays(paths: List[Path]) -> Iterable[ReplayEvent]:
    """
    Convenience helper to parse multiple replays in sequence.
    """
    for p in paths:
        yield from load_replay(p)



def fetch_random_ranked_replays_from_ballchasing(
    *,
    api_token: Optional[str] = None,
    rank: str = "champion_2",
    playlist: str = "ranked-doubles",
    sample_size: int = 10,
    download_dir: Optional[Path] = None,
) -> List[Path]:
    """
    Fetch a random sample of ranked replays from Ballchasing and save them to disk.
    - Uses the Ballchasing API to list replays for a given rank + playlist.
    - Randomly chooses up to ``sample_size`` replays from the result set.
    - Downloads each `.replay` file into ``download_dir`` (defaults to `data/replays`).
    Args:
        api_token: Ballchasing API token. If not provided, uses the
            BALLCHASING_TOKEN environment variable.
        rank: Rank identifier understood by Ballchasing
            (e.g. "champion_2", "diamond_1", etc.).
        playlist: Playlist identifier (e.g. "ranked-doubles").
        sample_size: How many random replays to download.
        download_dir: Directory where `.replay` files should be saved.
    Returns:
        A list of Paths to the downloaded `.replay` files.
    """
    base_url = "https://ballchasing.com/api"
    # Prefer explicit argument; fall back to environment variable.
    token = api_token or os.getenv("BALLCHASING_TOKEN")
    if not token:
        raise ValueError(
            "Ballchasing API token not provided "
            "(set BALLCHASING_TOKEN env var or pass api_token)."
        )
    # Default to project-local data/replays directory if none is supplied.
    if download_dir is None:
        project_root = Path(__file__).resolve().parent
        download_dir = project_root / "data" / "replays"
    download_dir.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({"Authorization": f"Bearer {token}"})
    # Step 1: list replays for the desired rank + playlist.
    params = {
        "playlist": playlist,
        "min-rank": rank,
        "max-rank": rank,
        "count": 100,  # get up to 100 results, then sample locally
    }
    resp = session.get(f"{base_url}/replays", params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    replays = data.get("list", [])
    if not replays:
        # No matches for this rank/playlist.
        return []
    # Step 2: randomly choose up to `sample_size` replay entries.
    chosen = random.sample(replays, k=min(sample_size, len(replays)))
    downloaded_paths: List[Path] = []
    for r in chosen:
        replay_id = r["id"]
        dest = download_dir / f"{replay_id}.replay"
        # If we already have this replay on disk, skip re-downloading.
        if dest.exists():
            downloaded_paths.append(dest)
            continue
        file_resp = session.get(f"{base_url}/replays/{replay_id}/file", timeout=60)
        file_resp.raise_for_status()
        dest.write_bytes(file_resp.content)
        downloaded_paths.append(dest)
    return downloaded_paths
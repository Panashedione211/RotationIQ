"""
Entry point for the RotationIQ replay analysis CLI.

For now this just wires together the high-level steps:
- Load .replay files from the data/replays directory
- (Optional) Download replays from Ballchasing into data/replays
- Parse replays into structured events
- Detect target scenarios (e.g. last-man situations)
- Build state vectors for detected moments
- Compute similarity against a reference set
"""

import os
from pathlib import Path

from replay_parser import fetch_random_ranked_replays_from_ballchasing


def main() -> None:
    root = Path(__file__).resolve().parent
    data_dir = root / "data" / "replays"

    print("RotationIQ – replay analysis prototype")
    print(f"Looking for replays in: {data_dir}")

    if not data_dir.exists():
        print("No replay directory found yet. Create it at 'data/replays' and add .replay files.")
        return

    # If you set BALLCHASING_TOKEN, we can fetch a small random sample automatically.
    # PowerShell example:
    #   $env:BALLCHASING_TOKEN="YOUR_TOKEN_HERE"
    token = os.getenv("BALLCHASING_TOKEN")
    if token:
        # Start small: fetch 10 random replays for a chosen rank.
        # Change rank to whatever you want (as supported by Ballchasing).
        rank = "champion_2"
        print(f"BALLCHASING_TOKEN found; downloading 10 random '{rank}' replays...")
        downloaded = fetch_random_ranked_replays_from_ballchasing(
            api_token=token,
            rank=rank,
            playlist="ranked-doubles",
            sample_size=10,
            download_dir=data_dir,
        )
        print(f"Downloaded/available: {len(downloaded)} replay(s).")
    else:
        print("BALLCHASING_TOKEN not set; skipping download step.")

    replays = sorted(p for p in data_dir.glob("*.replay") if p.is_file())
    if not replays:
        print("No .replay files found. Drop some replays into 'data/replays'.")
        return

    print(f"Found {len(replays)} replay(s).")
    # TODO: integrate replay_parser, scenario_detection, vector_builder, and similarity modules.


if __name__ == "__main__":
    main()


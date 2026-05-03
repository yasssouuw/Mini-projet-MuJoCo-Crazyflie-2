"""Download the Crazyflie 2 MJCF model files from Google DeepMind's MuJoCo Menagerie."""

from __future__ import annotations

import urllib.request
from pathlib import Path

BASE_URL = "https://raw.githubusercontent.com/google-deepmind/mujoco_menagerie/main/bitcraze_crazyflie_2"
ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models" / "bitcraze_crazyflie_2"
ASSETS_DIR = MODEL_DIR / "assets"

FILES = [
    "cf2.xml",
    "scene.xml",
    "cf2.png",
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
]

ASSET_FILES = [
    *(f"cf2_{i}.obj" for i in range(7)),
    *(f"cf2_collision_{i}.obj" for i in range(32)),
]


def download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {url}")
    urllib.request.urlretrieve(url, destination)


def main() -> None:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    for filename in FILES:
        download(f"{BASE_URL}/{filename}", MODEL_DIR / filename)

    for filename in ASSET_FILES:
        download(f"{BASE_URL}/assets/{filename}", ASSETS_DIR / filename)

    print(f"\nModel downloaded to: {MODEL_DIR}")
    print("You can now run: python -m src.simulate --steps 1000")


if __name__ == "__main__":
    main()

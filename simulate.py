"""Run a minimal MuJoCo simulation for the Crazyflie 2 model."""

from __future__ import annotations

import argparse
from pathlib import Path

import mujoco

from .hover_controller import hover_control

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = ROOT / "models" / "bitcraze_crazyflie_2" / "scene.xml"


def run_simulation(model_path: Path, steps: int, target_z: float, viewer: bool = False) -> None:
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model not found: {model_path}\n"
            "Run first: python -m src.download_model"
        )

    model = mujoco.MjModel.from_xml_path(str(model_path))
    data = mujoco.MjData(model)

    if viewer:
        import mujoco.viewer

        with mujoco.viewer.launch_passive(model, data) as v:
            for step in range(steps):
                data.ctrl[:] = hover_control(data.qpos, data.qvel, target_z=target_z)[: model.nu]
                mujoco.mj_step(model, data)
                v.sync()
                if step % 100 == 0:
                    print(f"step={step:04d} z={data.qpos[2]:.3f}")
    else:
        for step in range(steps):
            data.ctrl[:] = hover_control(data.qpos, data.qvel, target_z=target_z)[: model.nu]
            mujoco.mj_step(model, data)
            if step % 100 == 0:
                print(f"step={step:04d} z={data.qpos[2]:.3f}")

    print("Simulation finished.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Crazyflie 2 MuJoCo mini simulation")
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL)
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--target-z", type=float, default=1.0)
    parser.add_argument("--viewer", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_simulation(args.model, args.steps, args.target_z, args.viewer)


if __name__ == "__main__":
    main()

"""Very small baseline controller for the Crazyflie 2 MJCF model.

The original MJCF exposes four actuators: total thrust plus body moments.
This module computes a naive thrust command around hover. It is intentionally
simple and meant as a starting point for a real PID/LQR controller.
"""

from __future__ import annotations

import numpy as np

GRAVITY = 9.81
DEFAULT_MASS_KG = 0.027


def hover_control(qpos: np.ndarray, qvel: np.ndarray, target_z: float = 1.0) -> np.ndarray:
    """Return [thrust, roll_moment, pitch_moment, yaw_moment].

    Parameters
    ----------
    qpos:
        MuJoCo position vector. For a free body, z is usually qpos[2].
    qvel:
        MuJoCo velocity vector. For a free body, vertical speed is usually qvel[2].
    target_z:
        Desired altitude in meters.
    """
    z = float(qpos[2]) if qpos.size > 2 else 0.0
    zdot = float(qvel[2]) if qvel.size > 2 else 0.0

    kp_z = 0.8
    kd_z = 0.25
    hover_thrust = DEFAULT_MASS_KG * GRAVITY
    thrust = hover_thrust + kp_z * (target_z - z) - kd_z * zdot

    # Moments are zero for this baseline.
    return np.array([max(thrust, 0.0), 0.0, 0.0, 0.0], dtype=float)

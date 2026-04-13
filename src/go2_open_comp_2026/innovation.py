"""Simple innovation helpers for competition strategy."""

from __future__ import annotations


def command_scale_from_route(curvature: float, roughness: float) -> float:
    scale = 1.0 - 0.45 * max(0.0, curvature) - 0.35 * max(0.0, roughness)
    return min(1.0, max(0.25, scale))


def stability_bias(disturbance_score: float, body_tilt: float) -> float:
    bias = 1.0 + 0.5 * max(0.0, disturbance_score) + 0.4 * abs(body_tilt)
    return min(2.0, bias)


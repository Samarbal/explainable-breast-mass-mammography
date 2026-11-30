"""Quantitative checks for Grad-CAM heatmaps against expert masks.

Planned work: Pointing Game and energy-in-ROI. Optional deletion check.
Not implemented yet. Do not invent placeholder scores.
"""


def pointing_game(heatmap, mask) -> bool:
    raise NotImplementedError("Pointing Game is not implemented yet.")


def energy_in_roi(heatmap, mask) -> float:
    raise NotImplementedError("Energy-in-ROI is not implemented yet.")

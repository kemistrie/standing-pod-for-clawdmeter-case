#!/usr/bin/env python3
"""
Clawdmeter Standing Pod — parametric STL generator (v9, as printed)

A small dock/stand for the Clawdmeter desk buddy (Waveshare
ESP32-C6-Touch-AMOLED-2.16 in the MakerWorld "Claude desk buddy" case).
The robot's four angled feet drop into slots, the USB-C angle adapter
disappears into a channel underneath, and the cable leaves through the back.

Dependencies:
    pip install trimesh manifold3d shapely numpy

Usage:
    python3 generate_dock.py            # writes clawdmeter_standing_pod.stl

All dimensions in millimetres. Tweak the parameters below and re-run.
Coordinate system of the output: X = width, Y = height, Z = depth.
Print it lying on its back (largest flat face on the bed) — no supports.
"""

import numpy as np
import trimesh
from shapely.geometry import box as sbox
from trimesh.creation import extrude_polygon

# ----------------------------------------------------------------------------
# Parameters (v9 — the version that fits)
# ----------------------------------------------------------------------------
H        = 26.0    # total pod height
SINK     = 4.0     # how deep the feet sink in (robot keeps its proud stance)
FO       = 6.0     # front offset: slot start behind the front face
TOL      = 0.4     # per-side clearance around each foot
SLOT_LEN = 28.0    # slot length (feet are ~20.7 mm deep at 4 mm insertion —
                   # extra length so the angled heels never ride the back edge)

X0, X1   = 5.66, 72.09   # pod width = case width (66.43 mm), centred on feet
DEPTH    = 40.0          # pod depth
R        = 6.0           # corner/edge rounding radius of the footprint

# Feet X-ranges (mm, from the case model), front-to-back slots are identical
LEGS = [(14.2, 18.6), (29.2, 33.6), (44.2, 48.6), (59.2, 63.6)]

# USB-C channel ("Rinne"): 15 mm wide, floor at 4 mm, open at top and back
RINNE_X0, RINNE_X1 = 31.4, 46.4
RINNE_FLOOR        = 4.0

OUT = "clawdmeter_standing_pod.stl"

# ----------------------------------------------------------------------------
# Body: rounded-rectangle footprint, extruded, stood upright (Y = height)
# ----------------------------------------------------------------------------
poly = sbox(X0, 0, X1, DEPTH).buffer(-R).buffer(R)   # rounded rectangle
body = extrude_polygon(poly, H)                       # extrude height along Z
body.apply_transform(trimesh.transformations.rotation_matrix(
    -np.pi / 2, [1, 0, 0]))                           # height Z -> Y
body.apply_translation([0, 0, DEPTH])                 # normalise Z >= 0


def B(x0, x1, y0, y1, z0, z1):
    """Axis-aligned cut box in final coords (X width, Y height, Z depth)."""
    b = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b


# ----------------------------------------------------------------------------
# Cuts: 4 foot slots + USB-C channel
# ----------------------------------------------------------------------------
cuts = [
    B(x0 - TOL, x1 + TOL, H - SINK, H + 10, FO - 0.4, FO + SLOT_LEN)
    for (x0, x1) in LEGS
]
cuts.append(B(RINNE_X0, RINNE_X1, RINNE_FLOOR, H + 10, FO + 0.2, DEPTH + 8))

mesh = body
for c in cuts:
    mesh = trimesh.boolean.difference([mesh, c], engine="manifold")

assert mesh.is_watertight, "boolean result is not watertight"
mesh.export(OUT)
print(f"{OUT}: bounds={mesh.bounds.round(2).tolist()} "
      f"volume={mesh.volume:.0f} mm^3 faces={len(mesh.faces)}")

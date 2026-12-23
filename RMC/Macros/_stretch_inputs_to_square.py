"""
For controller TASers: transforms controller inputs by stretching them to meet the full input range square.
Inputs are stretched more the more diagonal they are -- inputs along an axis are not affected.

Note: Best used with the Full Input Range code:
https://docs.google.com/document/d/1y987VBlmfWBBl_BQXQ43OL9JhzSmj22LbQsSSA4fuyo/preview?tab=t.0#heading=h.c7bzg1gi39h5
"""
from dolphin import controller, event, memory # type: ignore
from Modules import mkw_classes as mkw
import Modules.macro_utils as utils

import math


RAW_GCN_OFFSET = 128
DIAGONAL_INPUT_STRETCH = 1.55  # Modify this if your diagonal inputs still aren't reaching corners. Keep it set >=1.

def clamp(x: int, l: int, u: int):
    return l if x < l else u if x > u else x

def stretch_to_square(raw_x, raw_y):
    # Adjust input to be centered on 0 and get angle (mod 90). Use complement of resulting angles greater than 45 for math reasons.
    adjusted_x = raw_x - RAW_GCN_OFFSET
    adjusted_y = raw_y - RAW_GCN_OFFSET
    input_angle = math.degrees(math.atan2(adjusted_y, adjusted_x)) % 90
    if (input_angle > 45):
        input_angle = 90 - input_angle
    
    # Map angle to a stretch factor between 1 (axial input) and max stretch factor (diagonal input). Quadratic fit to better match distance diff.
    stretch_factor = math.pow((input_angle / 45), 2) * (DIAGONAL_INPUT_STRETCH - 1) + 1
    new_x = int(stretch_factor * adjusted_x) + RAW_GCN_OFFSET
    new_y = int(stretch_factor * adjusted_y) + RAW_GCN_OFFSET
    return clamp(new_x, 0, 255), clamp(new_y, 0, 255)

def read_and_update_inputs():
    if mkw.RaceManager().state() not in (mkw.RaceState.COUNTDOWN, mkw.RaceState.RACE):
        return

    # Use raw GCN inputs for more precision (avoids blind spots in stretched inputs)
    gcn_controller = utils.DolphinGCController(controller)
    raw_inputs = gcn_controller.user_inputs()
    stretched_x, stretched_y = stretch_to_square(raw_inputs["StickX"], raw_inputs["StickY"])
    gcn_controller.set_inputs({
        "StickX": stretched_x,
        "StickY": stretched_y
    })

@event.on_frameadvance
def on_frame_advance():
    read_and_update_inputs()
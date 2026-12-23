"""
Modification of the optimize_EV script that uses your exact horizontal stick input

Usage: When holding left or right, neutral inputs will be added to optimize EV building via
leaning. Note that this version uses 0 as a neutral input rather than the opposite 1, so in
cases where you want maximum turn radius it's best to continue using the original.

Can be used for neutral gliding, supersliding, or any other lean-based EV tech.
Enable this with the RFH script to perform supergrinding.
"""
from dolphin import controller, event # type: ignore
from Modules import mkw_classes as mkw
from Modules.macro_utils import MKWiiGCController

def clamp(x: int, l: int, u: int):
    return l if x < l else u if x > u else x

@event.on_frameadvance
def on_frame_advance():
    if mkw.RaceManager().state() not in (mkw.RaceState.COUNTDOWN, mkw.RaceState.RACE):
        return
    if not mkw.KartSettings.is_bike():
        return

    ctrl = MKWiiGCController(controller)
    user_inputs = ctrl.user_inputs()
    kart_move = mkw.KartMove()

    if abs(kart_move.lean_rot()) + kart_move.lean_rot_increase() > kart_move.lean_rot_cap():
        ctrl.set_inputs({
            "StickX": 0,
        })

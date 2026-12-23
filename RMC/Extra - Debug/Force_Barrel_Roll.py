from dolphin import event, memory # type: ignore
from Modules import mkw_classes

BITFIELD4_INDEX = 3         # Field index of bitfield with barrel roll bit
BARREL_ROLL = 0x10          # Barrel roll bit (softWallDrift) location in bitfield (as hex)

@event.on_frameadvance
def frameadvance():
    race_state = mkw_classes.RaceManager().state()
    if race_state != mkw_classes.RaceState.RACE and race_state != mkw_classes.RaceState.COUNTDOWN:
        return
    
    # Get reference to bitfield4 and read value
    kart_state_ref = mkw_classes.KartState.chain(player_idx = 0)
    bitfield4_ref = kart_state_ref + 0x4 + (BITFIELD4_INDEX * 0x4)
    bitfield = memory.read_u32(bitfield4_ref)
    
    # Set barrel roll bit and write new bitfield value to memory if not already set
    if (bitfield & BARREL_ROLL == 0):
        bitfield += BARREL_ROLL
        memory.write_u32(bitfield4_ref, bitfield)
    
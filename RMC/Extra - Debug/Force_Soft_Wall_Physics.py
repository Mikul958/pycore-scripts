from dolphin import event, memory # type: ignore
from Modules import mkw_classes

BITFIELD4_INDEX = 3         # Field index of bitfield with UNK2 bit
UNK2 = 0x2                  # Wheels physics bit (UNK2) location in bitfield (as hex)
SOFT_WALL_PUSH = 0x8        # Soft wall push bit (somethingWallCollision) location in bitfield (as hex)

@event.on_frameadvance
def frameadvance():
    race_state = mkw_classes.RaceManager().state()
    if race_state != mkw_classes.RaceState.RACE and race_state != mkw_classes.RaceState.COUNTDOWN:
        return
    
    # Get reference to 4th bitfield and read value
    kart_state_ref = mkw_classes.KartState.chain(player_idx = 0)
    bitfield4_ref = kart_state_ref + 0x4 + (BITFIELD4_INDEX * 0x4)
    bitfield = memory.read_u32(bitfield4_ref)
    
    # Set UNK2 bit and write new bitfield value to memory if not already set
    if (bitfield & UNK2 == 0):
       bitfield += UNK2
       memory.write_u32(bitfield4_ref, bitfield)
    
    # Set soft wall push bit and write new bitfield value to memory if not already set
    if (bitfield & SOFT_WALL_PUSH == 0):
        bitfield += SOFT_WALL_PUSH
        memory.write_u32(bitfield4_ref, bitfield)
    
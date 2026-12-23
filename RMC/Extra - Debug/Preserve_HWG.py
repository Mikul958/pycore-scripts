from dolphin import event, memory # type: ignore
from Modules import mkw_classes

BITFIELD4_INDEX = 3         # Field index of bitfield with HWG bit
HWG = 0x20                  # Location of HWG bit in bitfield (as hex)
HWG_TIMER = 0x6C            # Location of HWG timer in kart state (as hex)

@event.on_frameadvance
def frameadvance():
    race_state = mkw_classes.RaceManager().state()
    if race_state != mkw_classes.RaceState.RACE and race_state != mkw_classes.RaceState.COUNTDOWN:
        return
    
    # Get reference to 4th bitfield and read value
    kart_state_ref = mkw_classes.KartState.chain(player_idx = 0)
    bitfield4_ref = kart_state_ref + 0x4 + (BITFIELD4_INDEX * 0x4)
    bitfield = memory.read_u32(bitfield4_ref)
    hwg_timer_ref = kart_state_ref + HWG_TIMER
    hwg_timer = memory.read_u32(hwg_timer_ref)
    
    # Set HWG bit and write new bitfield value to memory if not already set
    if (bitfield & HWG == 0):
       bitfield += HWG
       memory.write_u32(bitfield4_ref, bitfield)
       
    # Set HWG timer back to 10
    if (hwg_timer > 0):
        memory.write_u32(hwg_timer_ref, 10)
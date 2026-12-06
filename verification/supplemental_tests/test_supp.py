# Focused sign-off checks: traffic-light safety and mode transitions (RTL + GF180 GL).
import random, cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, Timer
MAIN_GREEN, MAIN_YELLOW, ALL_RED, SIDE_GREEN, SIDE_YELLOW, PED_WALK, NIGHT_ON, NIGHT_OFF = 0x8C, 0x8A, 0x89, 0xA1, 0x91, 0x49, 0x12, 0x00
PED, EMG, NIGHT, EXT = 1, 2, 4, 32
def safe(v):
    mr, my, mg, sr, sy, sg, pg, pr = [(v >> i) & 1 for i in range(8)]
    assert not (mg and (sg or sy)), f"main green with side green/yellow {v:#04x}"
    assert not (sg and (mg or my)), f"side green with main green/yellow {v:#04x}"
    assert not (pg and (mg or my or sg or sy)), f"ped green with vehicle green/yellow {v:#04x}"
    assert not (pg and pr), f"ped green and red {v:#04x}"
    assert v in (MAIN_GREEN, MAIN_YELLOW, ALL_RED, SIDE_GREEN, SIDE_YELLOW, PED_WALK, NIGHT_ON, NIGHT_OFF), f"illegal pattern {v:#04x}"
async def setup(dut, ui=0):
    cocotb.start_soon(Clock(dut.clk, 100, unit="ns").start())
    dut.ena.value = 1; dut.ui_in.value = ui; dut.uio_in.value = 0; dut.rst_n.value = 0
    await ClockCycles(dut.clk, 3)
    assert int(dut.uo_out.value) == MAIN_GREEN, "reset must give MAIN_GREEN (state 0)"
    dut.rst_n.value = 1; await FallingEdge(dut.clk)
def st(dut): return int(dut.uio_out.value) & 7

@cocotb.test()
async def test_emergency_from_every_state(dut):
    await setup(dut)
    assert int(dut.uio_oe.value) == 0x0F
    seen = set()
    for target in range(7):                       # walk to each reachable state (ped request makes S_PED_WALK reachable)
        dut.ui_in.value = PED
        for _ in range(60):
            if st(dut) == target: break
            await FallingEdge(dut.clk)
        assert st(dut) == target, f"state {target} not reached"
        seen.add(target)
        dut.ui_in.value = EMG; await Timer(10, unit="ns")
        assert int(dut.uo_out.value) == ALL_RED, f"emergency not immediate in state {target}"
        await FallingEdge(dut.clk); assert st(dut) == 5 and int(dut.uo_out.value) == ALL_RED
        await ClockCycles(dut.clk, 5); await FallingEdge(dut.clk)
        assert int(dut.uo_out.value) == ALL_RED and (int(dut.uio_out.value) >> 3) & 1 == 0, "emergency clears ped latch, holds ALL_RED_2"
        dut.ui_in.value = 0; await FallingEdge(dut.clk)
        assert st(dut) == 0 and int(dut.uo_out.value) == MAIN_GREEN, "release -> MAIN_GREEN via ALL_RED_2"
    assert seen == set(range(7))

@cocotb.test()
async def test_night_and_ped_transitions(dut):
    await setup(dut)
    dut.ui_in.value = PED; await FallingEdge(dut.clk); dut.ui_in.value = 0
    assert (int(dut.uio_out.value) >> 3) & 1 == 1
    dut.ui_in.value = NIGHT; await Timer(10, unit="ns")
    vals = []
    for _ in range(6):
        await FallingEdge(dut.clk); vals.append(int(dut.uo_out.value))
    assert set(vals) == {NIGHT_ON, NIGHT_OFF} and all(vals[i] != vals[i+1] for i in range(5)), f"night blink {vals}"
    assert (int(dut.uio_out.value) >> 3) & 1 == 0, "night clears ped latch"
    dut.ui_in.value = 0; await FallingEdge(dut.clk); assert int(dut.uo_out.value) == MAIN_GREEN
    # ped pulse during MAIN_GREEN -> walk after ALL_RED_2, latch cleared on walk entry
    dut.ui_in.value = PED; await FallingEdge(dut.clk); dut.ui_in.value = 0
    walk = False
    for _ in range(40):
        await FallingEdge(dut.clk); v = int(dut.uo_out.value); safe(v)
        if v == PED_WALK: walk = True; break
    assert walk and (int(dut.uio_out.value) >> 3) & 1 == 0

@cocotb.test()
async def test_random_invariants(dut):
    await setup(dut)
    rng = random.Random(2026)
    for n in range(6000):
        if n % 7 == 0:
            r = rng.random()
            ui = (PED if rng.random() < 0.3 else 0) | (EXT if rng.random() < 0.5 else 0) | (rng.choice([0, 1]) << 3)
            if r < 0.1: ui |= EMG
            elif r < 0.2: ui |= NIGHT
            dut.ui_in.value = ui
        if n % 1500 == 777:
            dut.rst_n.value = 0; await Timer(10, unit="ns")
            v = int(dut.uo_out.value); safe(v); u = int(dut.ui_in.value)
            assert v == (ALL_RED if u & EMG else v if u & NIGHT else MAIN_GREEN), f"reset output {v:#04x}"
            await FallingEdge(dut.clk); dut.rst_n.value = 1
        await Timer(10, unit="ns")
        v = int(dut.uo_out.value); safe(v)
        ui = int(dut.ui_in.value)
        if ui & EMG: assert v == ALL_RED
        elif ui & NIGHT: assert v in (NIGHT_ON, NIGHT_OFF)
        await FallingEdge(dut.clk)

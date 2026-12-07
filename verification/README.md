# Verification summary: Traffic Light Controller (`tt_um_traffic_light`)

GF180MCU (`gf180mcuD`, `gf180mcu_fd_sc_mcu7t5v0`), Tiny Tapeout TTGF26c, 1x1 tile, **10 MHz**.
Local sign-off (DUTh-FET Lab, 2026-12-07): **GO**. Verified design commit: `8b6d0d2fec16fc107cac23563b83da9770a5e829`
(this publication commit adds documentation only).

| Check | Result |
|---|---|
| RTL vs original student RTL | functionally identical: only the registration numbers were removed from the header comment of `src/project.v` (elaborated netlist identical) |
| Synthesis / place & route (LibreLane 3.0.14, as used by `tt-gds-action@ttgf26c`) | PASS: 205 logic cells, 16 % utilisation |
| Setup timing, all 9 corners (TT/SS/FF × nom/min/max RC) | worst +50.24 ns (reg→reg +74.03 ns, in→reg +64.15 ns, reg→out +67.76 ns, in→out +50.24 ns) |
| Hold timing, all corners | worst +0.50 ns |
| DRC / LVS / antenna | clean (route DRC 0, Magic DRC 0, LVS 0, antenna 0) |
| Official Tiny Tapeout precheck (local) | 13/13 PASS (incl. GF180 KLayout DRC) |
| RTL simulation (student cocotb tests) | PASS |
| Gate-level simulation (GF180 cells) | PASS |
| Formal equivalence RTL ↔ final netlist (Yosys) | proven 53/53 |
| Datasheet | [datasheet.pdf](datasheet.pdf) |

Files: `STA_AUDIT.md` (path groups per corner, DRV, clock skew), `IO_REQUIREMENTS.md` (external setup/hold per pin),
`precheck_results.md`, `*_results.xml` (cocotb), `supplemental_tests/` (focused sign-off tests, where used),
`VERIFY_local.md` (local run record; paths refer to the verification workstation).

Official GitHub Actions results for the published commit are shown in the repository's **Actions** tab.

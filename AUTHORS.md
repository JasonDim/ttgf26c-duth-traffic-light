# Authors and attribution

## Original student designers and authors
**Traffic Light Controller** (`tt_um_traffic_light`) was originally designed and developed by students of the
Integrated Circuit Design course at the Democritus University of Thrace (DUTh), Greece:

- MANOUSOGIORGAKIS ASTERIOS
- PETKARIS MILTIADIS
- POURSANIDIS IOANNIS
- NIKOLAOS SIKALIDIS
- IOANNIS STAMPOULIS
- TSAKPINIS CHRISTOS

Source of the names: info.yaml lists: "MANOUSOGIORGAKIS ASTERIOS, PETKARIS MILTIADIS, POURSANIDIS IOANNIS, NIKOLAOS SIKALIDIS, IOANNIS STAMPOULIS, TSAKPINIS CHRISTOS".

GitHub accounts of the original authors (taken from the original repository and its commit history):
- [@miltospetkaris](https://github.com/miltospetkaris): repository owner and author of all original commits

## Original repository
- Original repository: **[miltospetkaris/traffic-light](https://github.com/miltospetkaris/traffic-light)** (owner: [@miltospetkaris](https://github.com/miltospetkaris))
- Original commit that this adaptation is based on: `0c1a860feafbf93fbe1d605802777c9e8122ae38`
- Original contribution: Synchronous 2-way traffic-light controller (7-state Moore FSM) with pedestrian crossing, emergency all-red override, night flashing mode and selectable prescaler; RTL, cocotb testbench and technical report.

The original design, RTL, testbenches, documentation and all intellectual contributions belong to the credited student
authors. The complete original Git history, with the students' genuine commit authorship, is preserved in this repository.
The original repository was created from the Tiny Tapeout template; template commits by its authors (Tiny Tapeout)
are part of the preserved history where present.

## GF180MCU / TTGF26c adaptation
- GF180MCU (`gf180mcuD`) technology migration for the Tiny Tapeout TTGF26c shuttle, physical implementation (LibreLane),
  timing closure and verification: **Iason Dimopoulos**, DUTh-FET Lab, Democritus University of Thrace (DUTh).
- The student RTL was preserved without functional modifications (byte-identical to the original commit).
- Final operating frequency: **10 MHz**; one 1x1 GF180 tile. Local sign-off status: **GO**.

## Institutional context
DUTh-FET Lab, Democritus University of Thrace (DUTh), Greece: Integrated Circuit Design course,
IEEE-sponsored open-silicon educational fabrication programme (Tiny Tapeout TTGF26c).

## Licence and modifications
The original project is licensed under the Apache License 2.0 (see `LICENSE`, unchanged). All original copyright and
licence notices are preserved. In accordance with Apache-2.0 section 4(b), the following files were modified (or added)
by Iason Dimopoulos for the GF180MCU/TTGF26c adaptation (commit `bc129c3`; see the Git history for details):

- `.devcontainer/Dockerfile`
- `.github/workflows/docs.yaml`
- `.github/workflows/fpga.yaml`
- `.github/workflows/gds.yaml`
- `README.md`
- `info.yaml`
- `src/config.json`
- `test/Makefile`
- `AUTHORS.md`, the attribution section of `README.md`, `verification/` (publication documentation)

# All-corner STA audit: tt_um_traffic_light

Netlist `/foss/designs/DUTh_TTGF26c_students/builds/traffic-light/final/harden/runs/wokwi/final/nl/tt_um_traffic_light.nl.v`, SDC `/foss/designs/DUTh_TTGF26c_students/builds/traffic-light/final/harden/runs/wokwi/final/sdc/tt_um_traffic_light.sdc` (LibreLane/TT generic constraints), propagated clocks, SPEF per RC corner.

Setup (max) worst slack ns [violating endpoints / endpoints] per path group:

| Corner | reg→reg | in→reg | reg→out | in→out | Hold worst | Hold TNS | DRV slew/cap/fanout | Unconstr. | Clk insertion min/max, skew |
|---|---|---|---|---|---|---|---|---|---|
| nom_tt_025C_3v30 | +87.36 [0/32] | +72.26 [0/32] | +73.78 [0/12] | +55.14 [0/8] | +1.06 | +0.00 | 0/0/0 | 0 | 0.82/0.92, 0.10 |
| min_tt_025C_3v30 | +87.52 [0/32] | +72.33 [0/32] | +73.84 [0/12] | +55.23 [0/8] | +1.05 | +0.00 | 0/0/0 | 0 | 0.81/0.91, 0.10 |
| max_tt_025C_3v30 | +87.16 [0/32] | +72.17 [0/32] | +73.70 [0/12] | +55.03 [0/8] | +1.08 | +0.00 | 0/0/0 | 0 | 0.82/0.93, 0.10 |
| nom_ss_125C_3v00 | +74.41 [0/32] | +64.31 [0/32] | +67.90 [0/12] | +50.45 [0/8] | +2.39 | +0.00 | 5/0/0 | 0 | 1.57/1.76, 0.19 |
| min_ss_125C_3v00 | +74.73 [0/32] | +64.45 [0/32] | +68.02 [0/12] | +50.63 [0/8] | +2.36 | +0.00 | 5/0/0 | 0 | 1.56/1.75, 0.19 |
| max_ss_125C_3v00 | +74.03 [0/32] | +64.15 [0/32] | +67.76 [0/12] | +50.24 [0/8] | +2.42 | +0.00 | 5/0/0 | 0 | 1.58/1.78, 0.20 |
| nom_ff_n40C_3v60 | +92.73 [0/32] | +75.59 [0/32] | +76.28 [0/12] | +57.13 [0/8] | +0.51 | +0.00 | 0/0/0 | 0 | 0.49/0.55, 0.06 |
| min_ff_n40C_3v60 | +92.83 [0/32] | +75.64 [0/32] | +76.32 [0/12] | +57.19 [0/8] | +0.50 | +0.00 | 0/0/0 | 0 | 0.49/0.54, 0.06 |
| max_ff_n40C_3v60 | +92.62 [0/32] | +75.52 [0/32] | +76.23 [0/12] | +57.07 [0/8] | +0.52 | +0.00 | 0/0/0 | 0 | 0.49/0.56, 0.06 |

Setup TNS (ns) per group, worst corner:

- reg2reg: +0.000
- in2reg: +0.000
- reg2out: +0.000
- in2out: +0.000

Critical paths (setup) at the worst corner per group:

- reg2reg: +74.025 ns @ max_ss_125C_3v00: `_262_` → `_289_`
- in2reg: +64.146 ns @ max_ss_125C_3v00: `ui_in[4]` → `_266_`
- reg2out: +67.757 ns @ max_ss_125C_3v00: `_287_` → `uo_out[3]`
- in2out: +50.241 ns @ max_ss_125C_3v00: `ui_in[1]` → `uo_out[1]`

# Verification: traffic-light

- upstream commit: `0c1a860feafbf93fbe1d605802777c9e8122ae38`
- migration commit: `bc129c36b3e91640b1b50a6b448b35d9189ff1b0` (branch ttgf26c-migration)
- flow: LibreLane 3.0.14, PDK gf180mcuD 54435919abffb937387ec956209f9cf5fd2dfbee (harden/GL), precheck PDK e8daeda7, tt-support-tools 53ac72e
- RTL changes vs upstream: none (byte-identical)

| Step | Result |
|---|---|
| Harden (synth→PnR→signoff, GDS/LEF) | PASS |
| RTL cocotb | PASS — RESULT: PASS  testcases=4 failures=0  (/foss/designs/DUTh_TT |
| Gate-level cocotb (GF180 cells) | PASS — RESULT: PASS  testcases=4 failures=0  (/foss/designs/DUTh_TT |
| Official precheck | PASS — PRECHECK exit=0 testcases=13 failures=0  (/foss/designs/DUTh_TTGF26c_students/builds/traffic-light/final/precheck/precheck/reports/results.md) |
| Docs check | PASS |

## Physical / timing

| Metric | Value |
|---|---|
| stdcell_count (excl. fill/tap/endcap via synth) | 643 |
| synth_cell_count | 643 |
| stdcell_area_um2 | 8352.74 |
| die_bbox | 0.0 0.0 346.64 160.72 |
| utilization_stdcell | 0.160732 |
| setup_ws_worst_ns | 50.24095059962592 |
| setup_tns_worst_ns | 0 |
| hold_ws_worst_ns | 0.49640987170373385 |
| hold_tns_worst_ns | 0 |
| setup_vio_count | 0 |
| hold_vio_count | 0 |
| setup_r2r_ws_worst_ns | inf |
| max_slew_vio | 5 |
| max_cap_vio | 0 |
| max_fanout_vio | 0 |
| route_drc_errors | 0 |
| route_wirelength_um | 6529 |
| magic_drc_errors | 0 |
| klayout_drc_errors | n/a |
| lvs_errors | 0 |
| lvs_unmatched | 0 |
| antenna_violating_nets | 0 |
| antenna_violating_pins | 0 |
| illegal_overlaps | 0 |
| xor_diff | n/a |
| lint_errors | 0 |
| lint_warnings | 0 |
| inferred_latches | 0 |
| power_total_W | 0.00031029945239424706 |
| setup_ws[max_ff_n40C_3v60] | 57.06938727566694 |
| hold_ws[max_ff_n40C_3v60] | 0.5156608064282803 |
| setup_ws[max_ss_125C_3v00] | 50.24095059962592 |
| hold_ws[max_ss_125C_3v00] | 2.421880986530885 |
| setup_ws[max_tt_025C_3v30] | 55.031408543321845 |
| hold_ws[max_tt_025C_3v30] | 1.0803040989768296 |
| setup_ws[min_ff_n40C_3v60] | 57.18558588524579 |
| hold_ws[min_ff_n40C_3v60] | 0.49640987170373385 |
| setup_ws[min_ss_125C_3v00] | 50.62967433049941 |
| hold_ws[min_ss_125C_3v00] | 2.363105777944953 |
| setup_ws[min_tt_025C_3v30] | 55.235064308005185 |
| hold_ws[min_tt_025C_3v30] | 1.0487535581261167 |
| setup_ws[nom_ff_n40C_3v60] | 57.13276768948926 |
| hold_ws[nom_ff_n40C_3v60] | 0.5051054717454339 |
| setup_ws[nom_ss_125C_3v00] | 50.44572191643595 |
| hold_ws[nom_ss_125C_3v00] | 2.3896547639282755 |
| setup_ws[nom_tt_025C_3v30] | 55.14185530929205 |
| hold_ws[nom_tt_025C_3v30] | 1.0630039371840236 |

Artifacts: `/foss/designs/DUTh_TTGF26c_students/builds/traffic-light/final/harden/tt_submission/`
    64e96808152c90cf47a9920ab96284ba6c6690c700b2b771538cbdc905819d8d  tt_um_traffic_light.gds
    71dd4cdb610ec692d1c167eed64f379ab9b89be8d12aa63042b841913295bdcc  tt_um_traffic_light.lef
    2e3cbcad9e39feb03f9586ba152cc709007406ec28a9f3e83c4a90c0e1459caa  tt_um_traffic_light.v

## Timing classification

| Item | Result |
|---|---|
| Official TT flow acceptance (setup gate = TT corners, hold = all) | PASS |
| Typical-corner (TT) setup closure @ 10.000 MHz | PASS (WNS +55.03 ns) |
| All-corner setup closure (TT/SS/FF x nom/min/max) | PASS (worst +50.24 ns) |
| All-corner hold closure | PASS (worst +0.50 ns) |
| Estimated max frequency at TT / at all corners (from WNS) | 22.2 MHz / 20.1 MHz |
| Electrical DRV warnings (max slew / cap / fanout) | 5 / 0 / 0 |

| Corner | Setup WS (ns) | Hold WS (ns) |
|---|---|---|
| max_ff_n40C_3v60 | +57.07 | +0.52 |
| max_ss_125C_3v00 | +50.24 | +2.42 |
| max_tt_025C_3v30 | +55.03 | +1.08 |
| min_ff_n40C_3v60 | +57.19 | +0.50 |
| min_ss_125C_3v00 | +50.63 | +2.36 |
| min_tt_025C_3v30 | +55.24 | +1.05 |
| nom_ff_n40C_3v60 | +57.13 | +0.51 |
| nom_ss_125C_3v00 | +50.45 | +2.39 |
| nom_tt_025C_3v30 | +55.14 | +1.06 |

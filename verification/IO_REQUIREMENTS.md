# External I/O timing requirements: tt_um_traffic_light (clock period 100 ns)

Setup req = how long before the capturing rising clk edge (at the tile pin) the input must be stable; hold req = how long after (negative = may change before the edge). Values are worst over 9 corners; also shown for TT.

| Input | Setup req worst (ns) [corner] | Setup req TT (ns) | Hold req worst (ns) | Setup endpoint |
|---|---|---|---|---|
| ena | unconnected / no register path | | | |
| rst_n | 12.06 [max_ss_125C_3v00] | 6.08 | -0.56 | _284_/RN |
| ui_in[0] | 5.27 [max_ss_125C_3v00] | 2.64 | -0.38 | _292_/D |
| ui_in[1] | 29.76 [max_ss_125C_3v00] | 24.97 | -0.86 | uo_out[1] |
| ui_in[2] | 27.22 [max_ss_125C_3v00] | 23.81 | -0.45 | uo_out[1] |
| ui_in[3] | 15.35 [max_ss_125C_3v00] | 7.60 | -0.50 | _266_/D |
| ui_in[4] | 15.85 [max_ss_125C_3v00] | 7.83 | -0.42 | _266_/D |
| ui_in[5] | 9.33 [max_ss_125C_3v00] | 4.66 | -0.80 | _286_/D |
| ui_in[6] | unconnected / no register path | | | |
| ui_in[7] | unconnected / no register path | | | |
| uio_in[0] | unconnected / no register path | | | |
| uio_in[1] | unconnected / no register path | | | |
| uio_in[2] | unconnected / no register path | | | |
| uio_in[3] | unconnected / no register path | | | |
| uio_in[4] | unconnected / no register path | | | |
| uio_in[5] | unconnected / no register path | | | |
| uio_in[6] | unconnected / no register path | | | |
| uio_in[7] | unconnected / no register path | | | |

| Output | clk→out max (ns, worst corner) | clk→out min (ns, best corner) |
|---|---|---|
| uio_oe[0] | comb./none |  |
| uio_oe[1] | comb./none |  |
| uio_oe[2] | comb./none |  |
| uio_oe[3] | comb./none |  |
| uio_oe[4] | comb./none |  |
| uio_oe[5] | comb./none |  |
| uio_oe[6] | comb./none |  |
| uio_oe[7] | comb./none |  |
| uio_out[0] | 6.63 | 1.23 |
| uio_out[1] | 6.23 | 1.04 |
| uio_out[2] | 6.21 | 1.04 |
| uio_out[3] | 7.18 | 1.29 |
| uio_out[4] | comb./none |  |
| uio_out[5] | comb./none |  |
| uio_out[6] | comb./none |  |
| uio_out[7] | comb./none |  |
| uo_out[0] | 8.93 | 0.53 |
| uo_out[1] | 10.07 | 0.90 |
| uo_out[2] | 9.43 | 1.31 |
| uo_out[3] | 12.24 | 0.54 |
| uo_out[4] | 9.56 | 0.77 |
| uo_out[5] | 10.90 | 1.13 |
| uo_out[6] | 9.04 | 1.13 |
| uo_out[7] | 10.24 | 0.55 |

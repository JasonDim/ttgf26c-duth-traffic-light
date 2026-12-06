module safety_wrap(input [7:0] ui_in, input [7:0] uio_in, input ena, input clk, input rst_n, output bad);
  wire [7:0] uo, uio_out, uio_oe;
  tt_um_traffic_light dut(.ui_in(ui_in), .uo_out(uo), .uio_in(uio_in), .uio_out(uio_out), .uio_oe(uio_oe), .ena(ena), .clk(clk), .rst_n(rst_n));
  wire mg = uo[2], my = uo[1], sg = uo[5], sy = uo[4], pg = uo[6], pr = uo[7];
  assign bad = (mg & (sg | sy)) | (sg & (mg | my)) | (pg & (mg | my | sg | sy)) | (pg & pr)
             | (ui_in[1] & (uo != 8'h89)) | (uio_oe != 8'h0F);
endmodule

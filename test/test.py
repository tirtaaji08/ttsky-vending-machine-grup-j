import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge

# (ui_in, uo_out yang diharapkan setelah 1 clock)
SKENARIO = {
    "kopi":            [(1, 0x10), (2, 0x08), (16, 0x02), (0, 0x00)],
    "teh":             [(1, 0x10), (4, 0x08), (8, 0x04), (0, 0x00)],
    "saldo5_pilih_teh":   [(1, 0x10), (2, 0x08), (8, 0x01), (0, 0x00)],
    "saldo10_pilih_kopi": [(1, 0x10), (4, 0x08), (16, 0x01), (0, 0x00)],
    "koin_invalid":    [(1, 0x10), (0, 0x01), (0, 0x00)],
}

@cocotb.test()
async def test_project(dut):
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 5)
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1

    for nama, langkah in SKENARIO.items():
        for ui, harapan in langkah:
            dut.ui_in.value = ui
            await FallingEdge(dut.clk)
            assert int(dut.uo_out.value) == harapan, f"{nama}: ui_in={ui}"

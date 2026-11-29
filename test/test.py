import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start nanoV basic reset test")

    # Reloj de 12 MHz (~83.33 ns -> 84 ns)
    clock = Clock(dut.clk, 84, unit="ns")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)

    # Durante reset, las salidas SPI deben estar deshabilitadas (uio_oe[0:3] == 0)
    assert (int(dut.uio_oe.value) & 0x0F) == 0

    # Soltar reset y dejar correr algunos ciclos
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 50)
    dut._log.info("Basic reset and clock sequence passed")
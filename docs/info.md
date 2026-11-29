<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

This project is a port to **Tiny Tapeout GF180nm (TTGF26c)** of **nanoV**, a minimal RV32E bit-serial RISC-V processor originally designed by **Michael Bell** for Tiny Tapeout 04 ([MichaelBell/nanoV](https://github.com/MichaelBell/nanoV)).

The processor uses an external SPI RAM for instructions and data, with the SPI RAM and a UART connected to the bidirectional IOs (`uio`). The SPI RAM is clocked at the same speed as the input clock. The CPU has no instruction or data cache and effectively runs at `clock speed / 32`.

Key architectural details:
- Implements RV32E (plus 32x16 `MUL`), excluding `FENCE`, `EBREAK`, `ECALL`, and interrupts.
- Register `x3` (`gp`) is hardcoded to `0x00001000` and `x4` (`tp`) is hardcoded to `0x10000000` for compact RAM and peripheral addressing.
- General purpose outputs are mapped to `0x10000000` and inputs to `0x10000004`.
- The UART runs at `clock speed / 128` (data at `0x10000010`, status at `0x10000014`).

## How to test

Attach an SPI RAM (or use the [RP2040 emulated SPI RAM](https://github.com/MichaelBell/spi-ram-emu)) to the bidirectional pins and compile programs using the [nanoV-sdk](https://github.com/MichaelBell/nanoV-sdk).

When Reset is asserted, the SPI RAM outputs are disabled so the external memory can be reprogrammed easily.

## External hardware

Optional external SPI FRAM/SRAM or RP2040 SPI RAM emulator connected to the bidirectional pins (`uio`).
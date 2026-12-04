"""Virtual machine interpreter."""

import argparse
import csv
from pathlib import Path

from src.assembler import RULES


COMMAND_SIZE = 8
REGISTER_COUNT = 64
LOAD = 239
READ = 33
WRITE = 99
BITREVERSE = 161
WORD_BITS = 32


def bitreverse(value):
    """Reverse bits of a 32-bit integer."""
    result = 0

    for _ in range(WORD_BITS):
        result = (result << 1) | (value & 1)
        value >>= 1

    return result


def decode(binary):
    """Decode machine instruction."""
    value = int.from_bytes(binary, "little")
    opcode = value & 0xFF

    for _, code, widths, _ in RULES:
        if code == opcode:
            result = {"A": opcode}
            shift = 8
            for key, width in zip("BCD", widths):
                result[key] = (value >> shift) & ((1 << width) - 1)
                shift += width
            return result

    raise ValueError("Unknown opcode")


class VirtualMachine:
    """Virtual machine with unified memory."""

    def __init__(self):
        """Initialize registers and memory."""
        self.registers = [0] * REGISTER_COUNT
        self.memory = {}

    def execute(self, instruction):
        """Execute a virtual machine instruction."""
        opcode = instruction["A"]
        b = instruction["B"]
        c = instruction["C"]

        if opcode == LOAD:
            self.registers[b] = c
        elif opcode == READ:
            self.registers[c] = self.memory.get(b, 0)
        elif opcode == WRITE:
            self.memory[self.registers[b]] = self.registers[c]
        elif opcode == BITREVERSE:
            d = instruction["D"]
            address = self.registers[d] + c
            value = self.memory.get(b, 0)
            self.memory[address] = bitreverse(value)
        else:
            raise ValueError("Unsupported operation")

    def run(self, binary):
        """Load and execute machine code."""
        if len(binary) % COMMAND_SIZE:
            raise ValueError("Invalid binary size")

        for address, byte in enumerate(binary):
            self.memory[address] = byte

        for pc in range(0, len(binary), COMMAND_SIZE):
            command = bytes(
                self.memory[pc + i]
                for i in range(COMMAND_SIZE)
            )
            self.execute(decode(command))

    def dump(self, path, start, end):
        """Save memory range in CSV format."""
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["address", "value"])
            for address in range(start, end + 1):
                writer.writerow([
                    address, self.memory.get(address, 0)
                ])


def main():
    """Run binary program and save memory dump."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input")
    cli.add_argument("output")
    cli.add_argument("start", type=int)
    cli.add_argument("end", type=int)
    args = cli.parse_args()

    try:
        vm = VirtualMachine()
        vm.run(Path(args.input).read_bytes())
        vm.dump(args.output, args.start, args.end)
    except (OSError, ValueError) as error:
        cli.exit(1, f"Error: {error}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

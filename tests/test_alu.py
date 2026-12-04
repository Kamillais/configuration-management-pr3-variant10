"""Tests for bitreverse operation."""

import unittest

from src.assembler import parse, assemble
from src.interpreter import VirtualMachine, bitreverse


class ALUTests(unittest.TestCase):
    """Verify arithmetic and logic operations."""

    def test_zero(self):
        """Reverse zero."""
        self.assertEqual(bitreverse(0), 0)

    def test_one(self):
        """Reverse one."""
        self.assertEqual(bitreverse(1), 2147483648)

    def test_double_reverse(self):
        """Check double bit reversal."""
        self.assertEqual(bitreverse(bitreverse(123)), 123)

    def test_memory(self):
        """Verify result in memory."""
        source = """
        r0 = 1000
        r1 = 1
        mem[r0] = r1
        r2 = 2000
        mem[r2 + 0] = bitreverse(mem[1000])
        """

        vm = VirtualMachine()
        vm.run(assemble(parse(source)))

        self.assertEqual(vm.memory[2000], 2147483648)

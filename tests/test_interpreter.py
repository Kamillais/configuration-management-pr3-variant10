"""Tests for virtual machine memory operations."""

import unittest
from pathlib import Path

from src.assembler import parse, assemble
from src.interpreter import VirtualMachine


class InterpreterTests(unittest.TestCase):
    """Verify virtual machine operations."""

    def test_load(self):
        """Test loading a constant."""
        vm = VirtualMachine()
        vm.run(assemble(parse("r1 = 42")))
        self.assertEqual(vm.registers[1], 42)

    def test_copy(self):
        """Test copying an array."""
        source = Path("examples/copy.asm").read_text()
        vm = VirtualMachine()
        vm.run(assemble(parse(source)))

        result = [
            vm.memory[address]
            for address in range(2000, 2003)
        ]

        self.assertEqual(result, [10, 20, 30])

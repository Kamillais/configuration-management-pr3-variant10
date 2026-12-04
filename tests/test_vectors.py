"""Tests for vector bit reversal."""

import unittest
from pathlib import Path

from src.assembler import parse, assemble
from src.interpreter import VirtualMachine


class VectorTests(unittest.TestCase):
    """Verify three vector programs."""

    def test_vectors(self):
        """Check in-place reversal of seven elements."""
        vectors = [
            [1, 2, 3, 4, 5, 6, 7],
            [0, 10, 20, 30, 40, 50, 60],
            [255, 128, 64, 32, 16, 8, 4],
        ]

        for number, vector in enumerate(vectors, 1):
            with self.subTest(vector=number):
                path = Path(f"examples/vector{number}.asm")
                vm = VirtualMachine()
                vm.run(assemble(parse(path.read_text())))

                expected = [
                    int(f"{value:032b}"[::-1], 2)
                    for value in vector
                ]

                actual = [
                    vm.memory[1000 + i]
                    for i in range(7)
                ]

                self.assertEqual(actual, expected)

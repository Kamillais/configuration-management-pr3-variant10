"""Tests for binary machine code generation."""

import unittest

from src.assembler import parse, assemble


class BinaryTests(unittest.TestCase):
    """Verify machine code against specification."""

    def test_specification(self):
        """Verify binary encoding against the specification."""
        source = """
        r47 = 161
        r1 = mem[323]
        mem[r3] = r46
        mem[r32 + 466] = bitreverse(mem[347])
        """

        expected = bytes.fromhex(
            "EF 6F 28 00 00 00 00 00 "
            "21 43 01 00 80 00 00 00 "
            "63 83 0B 00 00 00 00 00 "
            "A1 5B 01 00 00 E9 00 04"
        )

        self.assertEqual(assemble(parse(source)), expected)

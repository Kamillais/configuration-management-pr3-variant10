"""Check intermediate fields against variant 10."""
import unittest
from pathlib import Path
from src.assembler import parse


class AssemblerTests(unittest.TestCase):
    """Verify all four instructions."""

    def test_spec(self):
        """Match the specification fields."""
        source = Path('examples/spec.asm').read_text()
        self.assertEqual(parse(source), [
            dict(A=239, B=47, C=161),
            dict(A=33, B=323, C=1),
            dict(A=99, B=3, C=46),
            dict(A=161, B=347, C=466, D=32),
        ])

    def test_invalid(self):
        """Reject invalid register numbers."""
        with self.assertRaises(ValueError):
            parse('r64 = 1')

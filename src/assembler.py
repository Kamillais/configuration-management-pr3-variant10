"""Translate algebraic assembly into instruction fields."""
import argparse
import re
from pathlib import Path

RULES = (
    (r'r(\d+)\s*=\s*(\d+)', 239, (6, 24), (0, 1)),
    (r'r(\d+)\s*=\s*mem\[(\d+)\]', 33, (31, 6), (1, 0)),
    (r'mem\[r(\d+)\]\s*=\s*r(\d+)', 99, (6, 6), (0, 1)),
    (r'mem\[r(\d+)\s*\+\s*(\d+)\]\s*=\s*bitreverse\(mem\[(\d+)\]\)',
     161, (31, 14, 6), (2, 1, 0)),
)


def parse_line(line):
    """Return validated instruction fields."""
    for pattern, opcode, widths, order in RULES:
        match = re.fullmatch(pattern, line)
        if match:
            values = [int(match.group(i + 1)) for i in order]
            if any(v >= 1 << w for v, w in zip(values, widths)):
                raise ValueError(f'Field out of range: {line}')
            return dict(zip('ABCD', [opcode, *values]))
    raise ValueError(f'Invalid instruction: {line}')


def parse(source):
    """Parse nonempty lines, ignoring comments."""
    lines = [line.split('#', 1)[0].strip() for line in source.splitlines()]
    return [parse_line(line) for line in lines if line]


def main():
    """Read assembly and display intermediate fields in test mode."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input')
    cli.add_argument('output', help='Reserved for stage 2')
    cli.add_argument('--test', action='store_true')
    args = cli.parse_args()
    try:
        instructions = parse(Path(args.input).read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        cli.exit(1, f'Error: {error}\n')
    if args.test:
        for instruction in instructions:
            print(', '.join(f'{k}={v}' for k, v in instruction.items()))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

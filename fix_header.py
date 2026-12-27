"""Install the previously verified cartridge header; keep entry branch intact."""
import sys
from pathlib import Path
p=Path(sys.argv[1]);b=bytearray(p.read_bytes())
header=(Path(__file__).parent/'assets/cartridge-header.bin').read_bytes()
assert len(header)==188 and 192<=len(b)<=33554432
b[4:192]=header
b[0xbd]=(-sum(b[0xa0:0xbd])-0x19)&255
b.extend(b'\xff'*(33554432-len(b)))
p.write_bytes(b)

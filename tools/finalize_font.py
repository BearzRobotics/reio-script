"""Make a font file valid and installable on Windows: complete name table, OS/2 style bits.
Usage: python tools/finalize_font.py <font.ttf> "<Family Name>" "<PostScriptFamily>" [version]
The version defaults to the contents of the VERSION file at the repository root."""
import sys, pathlib
from fontTools.ttLib import TTFont
path, family, ps = sys.argv[1:4]
version = sys.argv[4] if len(sys.argv) > 4 else (pathlib.Path(__file__).resolve().parent.parent / 'VERSION').read_text().strip()
f = TTFont(path)
name = f['name']
name.names = []
recs = {
    0: 'Released under the MIT License. See LICENSE in the RE_iO Script repository.',
    1: family,
    2: 'Regular',
    3: f'{ps}-Regular;{version}',
    4: f'{family} Regular',
    5: f'Version {version}',
    6: f'{ps}-Regular',
    13: 'MIT License. Permission is granted to use, copy, modify, merge, publish, distribute, sublicense and sell copies, subject to the notice in the LICENSE file.',
    14: 'https://opensource.org/license/mit',
}
for nid, s in recs.items():
    name.setName(s, nid, 3, 1, 0x409)   # Windows, Unicode BMP, en-US
    name.setName(s, nid, 1, 0, 0)       # Macintosh, Roman, English
os2 = f['OS/2']
os2.fsSelection = 0x40          # REGULAR
os2.fsType = 0                  # installable embedding
os2.usWeightClass = 400; os2.usWidthClass = 5
os2.ulCodePageRange1 = 1        # Latin 1 bit so the font is not rejected as "no codepage"
os2.ulCodePageRange2 = 0
f['head'].macStyle = 0
f.save(path)
print('finalized', path)

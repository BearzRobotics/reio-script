# Changelog

## 0.0.4
- **License: MIT.** The designer gave permission to publish the script as open source under the MIT License. `LICENSE` replaced (it was all rights reserved); README and docs updated.
- **Fonts rebuilt with `tools/finalize_font.py`.** The embedded copyright string said "All rights reserved"; it now states the MIT License, and the licence description and URL fields (name IDs 13 and 14) are filled in. The version fields said 0.0.2 although 0.0.3 was released; they now say 0.0.4. Glyphs and codepoints are unchanged (2,268 and 566 mapped characters, as before).
- **Version bookkeeping.** `VERSION` said 0.0.1 while README and CHANGELOG said 0.0.3; it now says 0.0.4. `finalize_font.py` reads the version from `VERSION` instead of a hard-coded default.
- Not done: `web/REiO-Script-typing-sheet.html` embeds the font and was not regenerated, so it still carries the previous name table.

## 0.0.3
- **Fix: both fonts failed to install on Windows ("not a valid font").** The name table was missing the full name, unique ID, version and PostScript name (name IDs 3 to 6), and the OS/2 table lacked the Regular style bit. Added `tools/finalize_font.py`, which writes a complete name table and sets the OS/2 bits. The glyphs are unchanged.
- Typing sheet regenerated with the corrected font embedded.

## 0.0.2
- Added the second font, **RE_iO Script Attested** (`font/REiO-Script-Attested.ttf`): only the 566 glyphs marked blue in chart 16180, with the same codepoints as the complete font. The complete font is unchanged.
- Added an explicit all-rights-reserved `LICENSE`.
- Added `tools/mksubset.py`.

## 0.0.1
First draft for review by the script's designer.
- Font with all 2,268 glyphs from chart i, traced from the chart images (Private Use Area, U+E000-U+E8DB).
- Glyph table with typing codes, attested flags (from chart 16180's blue cells), and Canepari place and manner labels.
- Typing sheet (HTML), Linux compose file, Windows AutoHotkey v2 script, macOS keyboard layout.
- Documentation and a list of open questions for the designer.

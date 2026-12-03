# LisaTeachText

A read-me viewer for the Apple Lisa Office System, like TeachText on the Mac: it shows a text file from the disk it is
on, in a window with a scroll bar. It never writes, prints or changes anything.

Why: a read-me on a Lisa disk has meant a LisaWrite document, and LisaWrite is tied to a Lisa's serial number and not
everyone has a copy. LisaTeachText is free, goes on the disk beside the read-me, and needs no other application.

Tool number **419329** in the GyroPilot series. Lisa Pascal, Workshop 3.0, Lisa Office System 3.1.

## What it shows

- Files whose names end in **.TEXT** (a Workshop text file: a header page, then 1,024-byte pages of lines, with DLE
  runs of spaces, as the Workshop Editor and LisaFetch write it) or **.TXT** (plain text from a PC or a Mac, with LF,
  CR LF or CR line ends), and names that hold **README**.
- Long lines are wrapped at a space to the width of the window, so a paragraph can be one line in the file; a word
  longer than the window is cut where the window ends. A tab goes to the next column of 8.
- Opened from its icon, it lists the text files on its own disk. One file whose name holds READ (or the only text file)
  opens at once; otherwise a letter or a click picks one. The list keeps 26 names: READ ones first, then A to Z.

## Keys (also in the Read menu)

| Key | Does |
|---|---|
| Space or N | next page |
| B | previous page |
| RETURN / BACKSPACE | one line down / up |
| T / E | top / end of the file |
| O | another text file (the list) |
| ? | help |

The scroll bar has arrows, page boxes, the gray above and below the thumb (a page), and a thumb to drag. Held down,
an arrow or page box waits 0.4 s, then repeats.

## Putting a read-me on a disk

Copy LisaTeachText to the disk (Duplicate on the desktop, then drag the copy) and put the read-me beside it as
README.TEXT or README.TXT: with the Workshop Editor, with LisaFetch, or from a PC with TorZidan's LisaFileSystemTool
(a name ending in .TEXT is written as a Workshop text file). Text files never show as icons on the Lisa desktop; the
tool finds them by reading the disk's directory.

## Limits

Characters above 127 are drawn as the Lisa font has them (a UTF-8 file shows odd characters for accents). Only the
tool's own disk is listed. Up to 3,000 lines in the window are kept per file.

## Building

Copy `sources/LTX-*.TEXT` to the Lisa as LTX/<name>.TEXT (LTX-MAIN.TEXT -> LTX/MAIN.TEXT and so on) and
`icon/LTXICONA.BIN` as LTX/ICON.BIN, then `R <LTX/MAKE` (compile, link, put the files in place as tool 419329, compile
the phrase file) and `R <LTX/INSTALL`. The same sources build byte for byte with TorZidan's LisaPascalCrossCompiler.

Tested on a Lisa 2/10 (3 December 2026, from a Floppy Emu) and in LisaEm.

MIT licence. Tim O'Connor (bmwcyclist / GyroPilot), 2026.

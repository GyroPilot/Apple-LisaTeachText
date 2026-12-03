# LisaTeachText changelog

## 1.0 -- 3 December 2026 -- RELEASE
- REV A released as 1.0 after Tim's test on the Lisa 2/10 (3 Dec, from a Floppy Emu): the read-me opened by
  itself; one click on an arrow moved one line, one on a page box or the gray one page; the thumb drag, the keys,
  the list and a wrapped plain-text file all worked. Only the version text changed (the About box says 1.0).
- The procedure Scan is called ScanDisk: the Workshop Linker refused the name (it clashes with an intrinsic unit
  routine); the program file is byte for byte the one tested, and the Workshop build matches the PC build.

## 0.1 REV A -- 3 December 2026 -- test build
- First build: lists the text files on its own disk (.TEXT, .TXT, README), opens a read-me at once, wraps long lines
  at a space, reads Workshop text files (header page, DLE runs) and plain LF / CR LF / CR files.
- Scroll bar (WmlSb): arrows, page boxes, the gray above and below the thumb, thumb drag; a 0.4 s wait before a held
  button repeats (in LisaEm a click is held long enough to repeat 2-3 times; on the real Lisa it is one step).

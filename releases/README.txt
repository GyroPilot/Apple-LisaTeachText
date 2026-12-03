LISATEACHTEXT 1.0 (3 December 2026)      tool 419329      Tim O'Connor (bmwcyclist)

You are reading this in LisaTeachText. It opened this file by itself because its name holds READ.

WHAT IT IS
LisaTeachText is a read-me viewer for the Lisa Office System, like TeachText on the Mac. It shows a text file from the disk it is on, in a window with a scroll bar. It never writes, prints or changes anything. A read-me for a Lisa disk no longer needs LisaWrite, which is tied to a Lisa's serial number and which not everyone has.

WHICH FILES IT SHOWS
Names that end in .TEXT (a Workshop text file, as the Workshop Editor and LisaFetch write it) or .TXT (plain text from a PC or a Mac, with LF, CR LF or CR line ends), and names that hold README. Long lines are wrapped at a space to the width of the window, so a paragraph can be one line in the file. A tab goes to the next column of 8.

OPENING
Open LisaTeachText from its icon. If one text file on its disk has READ in its name (or there is only one text file), it opens at once. Otherwise you get a list: press a letter or click a name. On a disk with hundreds of text files (a Workshop disk) the list keeps 26: names holding READ first, then A to Z, and it says that there are more.

KEYS
Space or N: next page.  B: previous page.  RETURN: one line down.  BACKSPACE: one line up.  T: top.  E: end.  O: another file.  ?: help.
The scroll bar works as in the other Lisa tools: arrows, page boxes, the gray above and below the thumb, and dragging the thumb. Held down, it waits half a second and then repeats.

PUTTING A READ-ME ON A DISK
Copy LisaTeachText to the disk (on the Lisa desktop: Duplicate, then drag the copy). Put the read-me beside it as README.TEXT or README.TXT: from the Workshop Editor, with LisaFetch, or from a PC with TorZidan's LisaFileSystemTool. The text files do not show as icons on the desktop: the desktop shows only files it knows. LisaTeachText finds them itself.

GOOD TO KNOW
Characters above 127 (accented letters) are drawn as the Lisa font has them; a PC file in UTF-8 shows odd characters for them. Only the disk LisaTeachText is on is listed. Up to 3,000 lines of a file are shown.

Tested on a Lisa 2/10 (3 December 2026, from a Floppy Emu) and in LisaEm. Free and open (MIT): github.com/GyroPilot/Apple-LisaTeachText

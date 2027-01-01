"""What the tools have to know about this game. `make init` of the template finds it in the exe, except for the sources
among LIBRARIES. After a correction, run `make refresh`; after another COMPILER or library, `make vc8` first.
"""

# the short name of the project; also what `// TODO NAME 0x...` comments start with
NAME = "HELLO"

# the game's full name
TITLE = "Hello, world"

# the file name of the original in res/orig/
EXE = "hello.exe"

# owner/name on GitHub, or empty
REPOSITORY = "opensagadev/decomp-template-msvc"

# what built the original: a name in tools/decomp-tools/vc8/compilers.py
COMPILER = "vc8-sp1"

# what it was built with: names in tools/decomp-tools/vc8/toolchain.json. The ones we compile go into src/lib/
LIBRARIES = ["dxsdk-aug2007"]

# the address ranges of the game's own code. What lies outside is not counted
CODE = [(0x00401000, 0x00401118)]

# addresses of library functions in CODE that have no name in config/functions.tsv
LIBRARY_FUNCTIONS = ()

# the exe's incremental-link jmp thunks: the first address, and the one behind the last. Both 0: it has none
THUNKS = (0x00000000, 0x00000000)

# where the data starts: past the end of .text
DATA = 0x0040a000

# the folder the original was built in, as its __FILE__ strings start
BUILT_AT = ""

# /MT or /MD: how the original was linked with the C runtime
CRT = "/MT"

# its compiler flags. /Gy only changes packaging: one COMDAT section per function, so each function's size is exact.
# tools/decomp-tools/docs/setup.md#flags says how to tell which flags the original had. C files get no /EHsc
CFLAGS = ["/nologo", "/c", "/O2", "/Oy", "/GS", "/EHsc", CRT, "/Gd", "/Gy", "/Z7"]

# files and folders of src/ that need other flags, proven by matching: {"lib/libvorbis/lib": {"/GS": "/GS-"}} replaces
# one, "" drops it, and {"/O2": "/O2 /Op"} adds one
EXCEPTIONS = {}

# whether it was linked with /opt:ref and /opt:icf: without what nothing uses, equal functions once
FOLDS = False

# windows, or console for a program that starts at main
SUBSYSTEM = "console"

# functions of the C runtime that the compiler calls on its own
HELPERS = {
    0x00401372: "@__security_check_cookie@4",
    0x00405200: "_memset",
    0x004098e0: "__allmul",
    0x00405160: "__aulldvrm",
    0x00409840: "__chkstk",
}

# .def files for DLLs that the toolchain has no import library for
IMPORTS = []

# the folder in src/ for a function that nothing places
GAME_FOLDER = "game"

# the game's own functions that were asm in its source: {address: the digest of its text}. Each entry pins one function, from
# its first line to the closing brace, so asm can neither grow nor sit in an inexact function. Adding one needs the
# maintainer; what it needs: tools/decomp-tools/docs/manifest.md, "Asm"
ASM = {}

# headers whose macros are asm of the game's own source: {file: sha256}. Only the functions in ASM may use them
ASM_MACROS = {}

# third-party code the game really was built from, asm and all, and its license: {path: sha256 of the file}. An edit to one
# of these files is checked like any other file
ALLOWED = {}

# files whose matched functions are not one contiguous run of the exe, though the linker lays a translation unit out
# contiguously: {file: why}. Inlines and templates the linker folded away can land elsewhere, and are listed here with what
# they are. Any other entry is debt: split the file, delete the entry (one that no longer interleaves with a file outside
# this table is an error, so the table only shrinks)
LAYOUT_EXEMPT = {}

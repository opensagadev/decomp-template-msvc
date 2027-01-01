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

# the exe's incremental-link jmp thunks: the first address, and the one behind the last. Both 0: it has none
THUNKS = (0x00000000, 0x00000000)

# where the data starts: past the end of .text
DATA = 0x0040a000

# the folder the original was built in, as its __FILE__ strings start
BUILT_AT = ""

# /MT or /MD: how the original was linked with the C runtime
CRT = "/MT"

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

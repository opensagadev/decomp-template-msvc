# Decompilation template for Visual C++ 2005

Start a matching decompilation of a Windows game that was built with Visual C++ 2005 (VC8): source that compiles into the
exact bytes of the original. The template has the compiler setup, the matching tools, the CI checks and the documentation that
[saga-pc](https://github.com/opensagadev/saga-pc) and [lij1](https://github.com/opensagadev/lij1) use.

It comes with a tiny sample game, `hello.exe`, so everything works before you add your own.
[docs/sample.md](docs/sample.md) is a first exercise with it: one of its five functions is still missing.

The badges show the sample:

<!-- progress -->
<img src="docs/badges/exact.svg" alt="exact match: 83.936%" width="194" height="28"> <img src="docs/badges/functions.svg" alt="functions matched: 4 / 5" width="217" height="28"> [![build](https://img.shields.io/github/actions/workflow/status/opensagadev/decomp-template-vc8/build.yml?branch=main&style=for-the-badge&label=build)](https://github.com/opensagadev/decomp-template-vc8/actions/workflows/build.yml)

<details>
<summary>What the numbers mean, and more detail</summary>

- **Exact match**: 209 of 249 bytes of game code sit in functions that compile to the
  original's exact bytes. One differing instruction and the whole function does not count.
- **Functions matched**: by count, 4 of 5 game functions. Statically linked libraries are
  not counted.
- 0 more are written but not exact, 0 are not written but have a name, and
  1 have no name yet.
- What each number counts exactly: [docs/manifest.md](docs/manifest.md#what-is-counted).

</details>
<!-- /progress -->

## Start your own

1. Click **Use this template** above, then **Create a new repository**, and clone it with
   `git clone --recurse-submodules`.
2. Set it up. You need Linux or WSL ([the packages](docs/setup.md#tools)):

   ```sh
   make setup                       # compiler, SDK, wibo, Python packages, git hooks
   . .venv/bin/activate             # in every new shell
   ```

3. Give it your copy of the game:

   ```sh
   make init EXE=/path/to/Game.exe NAME=GAME TITLE="The full name"
   git add -A && git commit -m "Set up GAME"
   ```

   That takes about a minute. It finds the functions of the game and names those of the C runtime and the DirectX SDK, writes the
   hashes that let CI check matches without the game, replaces the sample, and gives the repository its own README.
   The executable goes into `res/orig/`, which Git ignores: it is never committed.

4. Write [the first functions](docs/workflow.md#the-first-functions).

## Is it the right template?

- **Only for Visual C++ 2005.** `make init` reads the linker version from the executable and stops if it isn't 8.0. Another
  compiler needs other flags, other tools and other notes.
- **The code has to be readable.** An executable that is packed, or wrapped by a copy protection, is refused too. Look for a
  release without one.
- **32-bit x86, linked for 0x400000**, which is the usual address.

## What is in it

| | |
|---|---|
| `make match`, `make diff` | compare a function with the original, side by side |
| `make next`, `make brief`, `make new` | pick a function, see what is known about it, start it |
| `make proof` | format, compare, update the numbers: run it before every commit |
| `make link` | link the source into a program, with stand-ins for what is missing |
| `make ghidra-import` | optional: a Ghidra project that knows what the repository knows |
| CI | checks every match by hash, the format and the source rules on each pull request, and comments what changed |

The tools are a submodule, [decomp-tools](https://github.com/opensagadev/decomp-tools). Dependabot opens a pull request when it has
a new version, so your repository keeps up without this template. All pages are listed in [docs/README.md](docs/README.md).

## License

[GNU GPL version 3](LICENSE), like the projects that it comes from. So is what you make from it.
[docs/credits.md](docs/credits.md) names them.

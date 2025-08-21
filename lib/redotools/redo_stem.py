from __future__ import annotations

from pathlib import Path


def redo_stem(dofile: Path, target: Path) -> Path:
    """
    Synthesize redo's $2 as would have been passed to $dofile, by stripping the
    correct set of extensions from $target.

    >>> redo_stem(Path('dofiles/default.y.do'), Path('src/path/outfile.x.y'))
    PosixPath('src/path/outfile.x')

    """
    if dofile.name.startswith("default.") and dofile.suffix == ".do":
        default_suffix = "".join(dofile.suffixes[:-1])
        stem = target.name.removesuffix(default_suffix)
        return target.with_name(stem)
    elif dofile.name == target.name + ".do":
        return target
    else:
        raise AssertionError(
            f"no match and no default! (target:{target} dofile:{dofile})"
        )


def main():
    from sys import argv

    args = tuple(Path(arg) for arg in argv[1:])
    print(redo_stem(*args))


if __name__ == "__main__":
    raise SystemExit(main())

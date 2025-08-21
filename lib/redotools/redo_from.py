from __future__ import annotations

from pathlib import Path

from .redo_stem import redo_stem
from .redo_whichdo_ifchange import redo_whichdo_ifchange


def redo_from(
    dopath: Path, target: Path, tmp: Path
) -> tuple[Path, tuple[Path, ...]]:
    """
    Synthetically run a .do script, as if `redo $target` had been invoked at
    $dopath. $tmp should be the temporary file already generated for $target by
    redo.
    """
    tmp = tmp.absolute()
    dofile = redo_whichdo_ifchange(dopath, target)
    dodir = dofile.parent
    target_stem = redo_stem(dofile, target)

    return dodir, (
        dofile.relative_to(dodir),
        target.relative_to(dodir),
        target_stem.relative_to(dodir),
        tmp.absolute(),
    )


def main():
    from sys import argv

    args = tuple(Path(arg) for arg in argv[1:])
    cwd, cmd = redo_from(*args)

    from subprocess import check_call

    check_call(("echo",) + cmd, cwd=cwd)


if __name__ == "__main__":
    raise SystemExit(main())

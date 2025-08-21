from __future__ import annotations

from os import environ
from pathlib import Path
from subprocess import check_call


def redo_whichdo_ifchange(dopath: Path, target: Path) -> Path:
    """
    Wrapper for redo-whichdo that returns the dofile to actually use, while
    establishing proper dependencies on it.

    >>> redo_whichdo_ifchange(Path('testdata/redo'), Path('x/y/outfile.x'))
    PosixPath('testdata/redo/default.x.do')

    """

    from subprocess import PIPE
    from subprocess import Popen

    redo_whichdo = Popen(
        ("show", "redo-whichdo", target),
        stdout=PIPE,
        encoding="UTF-8",
        cwd=dopath,
    )

    assert redo_whichdo.stdout

    for line in redo_whichdo.stdout:
        dofile = dopath / line.strip()

        ifcreate: list[Path] = []
        if dofile.exists():
            if ifcreate:
                check_call(("show", "redo-ifcreate", *ifcreate))
            check_call(("show", "redo-ifchange", dofile))
            return dofile
        else:
            ifcreate.append(dofile)
    else:
        raise FileNotFoundError("No dofile found.")


def which(cmd: str) -> str:
    import shutil

    result = shutil.which(cmd)
    assert result
    return result


def main():
    from sys import argv

    args = tuple(Path(arg) for arg in argv[1:])

    # with fake_redo():
    print(redo_whichdo_ifchange(*args))


### doctesting
import contextlib

import pytest


@contextlib.contextmanager
def fake_redo():
    # if "REDO" in environ:
    #    yield environ
    # else:
    orig = environ.copy()

    environ["REDO"] = which("redo")
    environ["REDO_BASE"] = environ["PWD"]
    environ["REDO_TARGET"] = str("target")
    environ["REDO_UNLOCKED"] = "1"  # don't add anything from test to .redo db
    yield environ
    environ.clear()
    environ.update(orig)


@pytest.fixture(autouse=True)
def fake_redo_():
    with fake_redo() as result:
        yield result


if __name__ == "__main__":
    raise SystemExit(main())

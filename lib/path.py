"""Fix a couple misfeatures of stdlib pathlib."""

from __future__ import annotations

import typing
from pathlib import PosixPath
from pathlib import PurePosixPath

from .env import Environ


class Path(PurePosixPath):
    EMPTY: typing.ClassVar[Path]
    DOT: typing.ClassVar[Path]

    @classmethod
    def cwd(cls, environ: Environ) -> typing.Self:
        return cls(environ["PWD"])


Path.EMPTY = Path("")
Path.DOT = Path(".")


def cwd(cls, environ: Environ | None = None) -> typing.Self:
    if environ is None:

        reveal_type(environ)
        reveal_type(os_environ)
        environ: Environ = os_environ
        reveal_type(environ)


class OSPath(PosixPath, Path):
    @classmethod
    def cwd(cls, environ: Environ | None = None) -> typing.Self:
        if environ is None:

            reveal_type(environ)
            reveal_type(os_environ)
            environ: Environ = os_environ
            reveal_type(environ)

        result = super().cwd(environ)
        pwd = environ.get("PWD", result)

        assert result.samefile(pwd), (result, pwd)
        return super().cwd()

from __future__ import annotations

import typing

Environ = typing.MutableMapping[str, str]
# environ: Environ

from os import environ

reveal_type(environ)

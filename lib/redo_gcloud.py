from __future__ import annotations

from pathlib import Path
from subprocess import PIPE
from subprocess import Popen
from subprocess import check_call
from typing import IO

ShArg = str | Path
ShCommand = tuple[ShArg, ...]
ShPipeline = list[Popen[bytes]]
STDIN, STDOUT, STDERR = 0, 1, 2


def execvp(command: ShCommand):
    from os import execvp

    return execvp(command[0], command)


def pipe(*commands: ShCommand) -> ShPipeline:
    pipeline: ShPipeline = []
    next_stdin = None
    for command in reversed(commands):
        proc = pipe1(command, next_stdin)
        pipeline.append(proc)
        next_stdin = proc.stdin

    if next_stdin is not None:
        next_stdin.close()  # otherwise we deadlock

    return pipeline


def pipe_wait(pipeline: ShPipeline):
    for proc in pipeline:
        assert proc.wait() == 0, proc


def pipe1(command: ShCommand, next_stdin: IO[bytes] | None) -> Popen[bytes]:
    proc = Popen(command, stdin=PIPE, stdout=next_stdin, close_fds=False)

    if next_stdin is not None:
        next_stdin.close()

    return proc


def pipe_to(cmd: ShCommand) -> Path:
    """Analogue to bash `>( $cmd )`"""
    proc = Popen(cmd, stdin=PIPE, close_fds=False)
    assert proc.stdin

    from os import set_inheritable

    set_inheritable(proc.stdin.fileno(), True)

    return Path("/dev/fd") / str(proc.stdin.fileno())


def redirect(mode: str, redirections: dict[int, Path]):
    """Analogue to the shell `exec $fd>$path` statement."""
    from os import dup2

    for fd, path in redirections.items():
        with path.open(mode) as path:
            from os import set_inheritable

            set_inheritable(path.fileno(), True)

            dup2(path.fileno(), fd)


def tee_to_redo_stamp():
    redo_stamp = pipe_to(("redo-stamp",))
    tee = pipe_to(("tee", redo_stamp))
    redirect("w", {STDOUT: tee})


def tee_to_redo_stamp0(cmd: ShCommand):
    from os import close
    from os import dup

    orig_stdout = dup(1)
    pipe(cmd, ("tee", f"/dev/fd/{orig_stdout}"), ("redo-stamp",))
    close(orig_stdout)


def redo_gcloud(command: tuple[str, ...], id: str):
    check_call(("redo-ifchange", __file__, "../.hourly.txt"), close_fds=False)
    tee_to_redo_stamp(("show", *command, id, "--format=json"))


def list_folders_of_folder(folder: str):
    return list_folders_of("folder", folder)


def list_folders_of_organization(organization: str):
    return list_folders_of("organization", organization)


def list_folders_of(parent_type: str, parent_id: str):
    return execvp((
        "show",
        "gcloud",
        "resource-manager",
        "folders",
        "list",
        f"--{parent_type}",
        parent_id,
        "--format=get(name)",
    ))

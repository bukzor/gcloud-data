from os import close, pipe
from subprocess import PIPE, Popen, check_call

read, write = pipe()
tee = Popen(("tac",), stdin=read)
close(read)

check_call(("seq", "3"), stdout=write)
close(write)

tee.wait()

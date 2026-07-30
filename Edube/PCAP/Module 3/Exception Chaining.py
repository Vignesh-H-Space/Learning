class ProcessError(Exception):
    pass

def run_process():
    try:
        int("invalid")
    except ValueError as e:
        raise ProcessError("Process failed") from e

try:
    run_process()
except ProcessError as pe:
    if pe.__cause__ is not None:
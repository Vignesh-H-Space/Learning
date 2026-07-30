class ProcessError(Exception):
    pass

def run_process():
    try:
        int("invalid")
    except ValueError as e:
        raise ProcessError("Process failed") from e

class PrimaryError(Exception):
    pass
class SecondaryError(Exception):
    pass
class ErrorHandler:
    def execute(self, mode):
class PrimaryError(Exception):
    pass
class SecondaryError(Exception):
    pass
class ErrorHandler:
    def execute(self, mode):
         try:
            raise PrimaryError("Level 1")
        except PrimaryError as e:
            if mode == 1:
                raise SecondaryError("Level 2")
            else:
                raise SecondaryError("Level 2") from e
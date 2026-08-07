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
            
handler = ErrorHandler()
try:
    handler.execute(1)
except SecondaryError as se1:
    c1_context = type(se1.__context__).__name__
    c1_cause = type(se1.__cause__).__name__
try:
    handler.execute(2)
except SecondaryError as se2:
    c2_context = type(se2.__context__).__name__
    c2_cause = type(se2.__cause__).__name__
        
print(f"{c1_context}, {c1_cause}")
print(f"{c2_context}, {c2_cause}")
# Defines a custom Exception subclass that calls Exception.__init__
# and then overwrites self.args before being caught and printed.

class Ex(Exception):
    def __init__(self, msg):
        Exception.__init__(self, msg + msg)
        self.args = (msg,)


try:
    raise Ex('ex')
except Ex as e:
    print(e)
except Exception as e:
    print(e)

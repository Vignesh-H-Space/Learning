class BaseProcessor:
    def __init__(self, **kwargs):
        self.log = ["Base"]
        super().__init__(**kwargs)
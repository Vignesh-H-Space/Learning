class BaseProcessor:
    def __init__(self, **kwargs):
        self.log = ["Base"]
        super().__init__(**kwargs)
        
class TextFilter(BaseProcessor):
    def __init__(self, strict=False, **kwargs):
        super().__init__(**kwargs)
        self.log.append(f"Text({strict})")
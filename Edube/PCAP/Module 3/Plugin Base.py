class PluginBase:
    plugins = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if hasattr(cls, 'process'):
            cls.plugins.append(cls)

class AudioPlugin(PluginBase):
    def process(self):
        return "Audio"
    
class VideoPlugin(PluginBase):
    pass

class HDVideoPlugin(VideoPlugin):
    def process(self):
        return "HD Video"
    
class BrokenPlugin(PluginBase):
    def process(self):
        return "Broken"
        
BrokenPlugin.plugins.clear()


try:
    print(len(PluginBase.plugins))
    print(len(AudioPlugin.plugins))
    print(len(VideoPlugin.plugins))
except Exception as e:
    print(type(e).__name__)
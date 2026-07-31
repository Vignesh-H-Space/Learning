class RegistryMeta(type):
    registry = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if name != "BaseNode":
            mcs.registry[name] = cls
        return cls

class BaseNode(metaclass=RegistryMeta):
    def process(self, data):
        return data

class AlphaNode(BaseNode):
    def process(self, data):
        return data + 10

class BetaNode(BaseNode):
    def process(self, data):
        return data * 2

class GammaNode(AlphaNode, BetaNode):
    def process(self, data):
        data = super().process(data)
        return data - 5

def run_pipeline(start_val):
    current = start_val
    for name, node_class in RegistryMeta.registry.items():
        node = node_class()
        current = node.process(current)
    return current

result = run_pipeline(5)

print(len(RegistryMeta.registry))
print(issubclass(GammaNode, BaseNode))
print(result)

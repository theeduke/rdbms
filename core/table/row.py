from types import MappingProxyType

class Row:
    def __init__(self, values):
        # defensive copy + freeze
        self._values = MappingProxyType(dict(values))

    def get(self, key):
        return self._values.get(key)

    def __getitem__(self, key):
        return self._values[key]

    def as_dict(self):
        # return a mutable copy for external use
        return dict(self._values)

    def __repr__(self):
        return f"Row({dict(self._values)})"

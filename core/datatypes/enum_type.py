from core.datatypes.basetype import Datatype

class EnumType(Datatype):
    def __init__(self, allowed_values):
        if not allowed_values:
            raise ValueError("EnumType requires atleast one allowed value")
        self.allowed_values = set(allowed_values)
        
    def is_valid(self, value):
        return value in self.allowed_values
    
    def error_message(self, value):
        allowed = ",".join(repr(v) for v in self.allowed_values)
        return f"Value '{value}' is not one of: {allowed}"
    
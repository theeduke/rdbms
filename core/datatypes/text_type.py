from core.datatypes.basetype import Datatype

class TextType(Datatype):
    def is_valid(self, value):
        return isinstance(value, str)
    
    def error_message(self, value):
        return f"Value {value} is not valid text"
from core.datatypes.basetype import Datatype

class BooleanType(Datatype):
    def is_valid(self, value):
        # accept only bool
        return isinstance(value, bool)
        
    def error_message(self, value):
        return f"Value {value} is not bool"
        
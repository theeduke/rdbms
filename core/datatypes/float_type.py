from core.datatypes.basetype import Datatype

class FloatType(Datatype):
    def is_valid(self, value):
        #reject booleans
        if isinstance(value, bool):
            return False
        #reject integers
        if isinstance(value, int):
            return False
        
        return isinstance(value, float)
    
    def error_message(self, value):
        if isinstance(value, bool):
            return "Boolean value is not valid floag"
        
        if isinstance(value, int):
            return "Intger value is not valid float"
        
        return f"Value {value} is not a valid float"
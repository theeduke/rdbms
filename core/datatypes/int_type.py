from core.datatypes.basetype import Datatype

class IntType(Datatype):
    def is_valid(self, value):
        #reject booleans explicitly
        if isinstance(value, bool):
            return False
        
        #accept real integers
        return isinstance(value, int)
    
    def error_message(self, value):
        if isinstance(value, bool):
            return "Boolean value is not an intger"
        return f"value '{value}' is not an integer"
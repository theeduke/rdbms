from decimal import Decimal
from core.datatypes.basetype import Datatype

class DecimalType(Datatype):
    #handle decimal especially for monetary calculations
    def is_valid(self, value):
        return isinstance(value, Decimal)
    
    def error_message(self, value):
        return f"Value {value} is not a valid Decimal type"
    
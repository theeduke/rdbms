from uuid import UUID
from core.datatypes.basetype import Datatype

class UUIDTYPE(Datatype):
    def is_valid(self, value):
        return isinstance(value, UUID)
    
    def error_message(self, value):
        return f"Value 'value' is not a valid UUID"
'''
Docstring for core.datatypes.basetype
is_valid(value) -> bool
error_message(value) -> string

'''
class Datatype:
    def is_valid(self, value):
        raise NotImplementedError
    
    def error_message(self, value):
        raise NotImplementedError
    
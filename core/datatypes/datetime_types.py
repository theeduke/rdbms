from datetime import date, time, datetime
from core.datatypes.basetype import Datatype

class DateType(Datatype):
    def is_valid(self, value):
        #datetime is a subclass of date so is excluded
        return isinstance(value, date) and not isinstance(value,datetime)
    
    def error_message(self, value):
        return f"Value {value} is not a valid DATE"
    
class TimeType(Datatype):
    def is_valid(self, value):
        return isinstance(value, time)
    
    def error_message(self, value):
        return f"Value '{value}' is not a valid TIME"
    
class DateTimeType(Datatype):
    def is_valid(self, value):
        return isinstance(value, datetime)
    
    def error_message(self, value):
        return f"Value '{value}is not valid DATETIME'"
        
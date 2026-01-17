class Column:
    def __init__( self, name, datatype, nullable = True, constraints=None):
        
        self.name = name
        self.datatype = datatype
        self.nullable = nullable
        self.constraints = constraints or []
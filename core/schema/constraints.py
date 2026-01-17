class Constraint:
    def __init__(self, name= None):
        self.name = name
        self.table = None #will be bound later by TableSchema
        
    def bind(self, table):
        self.table=table
        
class PrimaryKeyConstraint(Constraint):
    def __init__(self, columns,name=None):
        super().__init__(name)
        if not columns:
            raise ValueError("Primary key must have at least one column")
        self.columns = tuple(columns)

class UniqueConstraint(Constraint):
    def __init__(self, columns,name=None):
        super().__init__(name)
        if not columns:
            raise ValueError("Unique constraint must have atleast one column")
        self.columns = tuple(columns)
        
class ForeignKeyConstraint(Constraint):
    def __init__(
        self,
        local_columns,
        referenced_table,
        referenced_columns,
        *,
        on_update="RESTRICT",
        on_delete="RESTRICT",
        name=None,
    ):
        super().__init__(name)

        if not local_columns:
            raise ValueError("Foreign key must have at least one local column")

        if not referenced_columns:
            raise ValueError("Foreign key must reference at least one column")

        if len(local_columns) != len(referenced_columns):
            raise ValueError(
                "Foreign key local and referenced columns must match in length"
            )

        on_update = on_update.upper()
        on_delete = on_delete.upper()

        allowed = {"RESTRICT", "CASCADE"}
        if on_update not in allowed:
            raise ValueError(f"Invalid on_update action: {on_update}")

        if on_delete not in allowed:
            raise ValueError(f"Invalid on_delete action: {on_delete}")

        self.local_columns = tuple(local_columns)
        self.referenced_table = referenced_table  # table name (string)
        self.referenced_columns = tuple(referenced_columns)
        self.on_update = on_update
        self.on_delete = on_delete

class CheckConstraint(Constraint):
    def __init__(self, predicate,name=None):
        super().__init__(name)
        if not callable(predicate):
            raise ValueError ("Check constraint predicate must be callable")
        self.predicate = predicate
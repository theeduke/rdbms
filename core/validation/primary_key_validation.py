class PrimaryKeyValidator:
    def __init__(self, table_schema):
        self.schema = table_schema
        self.primary_key = table_schema.get_primary_key()
        
    def validate(self, new_row, existing_rows):
        """
        new_row: dict [str, Any]
        existing_rows: iterable[dict[str, Any]]
        
        """
        #no primary key = nothing to validate
        if self.primary_key is None:
            return
        
        pk_columns = self.primary_key.columns
        new_key = tuple(new_row.get(col) for col in pk_columns)
        
        for row in existing_rows:
            existing_key = tuple(row.get(col) for col in pk_columns)
            if new_key == existing_key:
                raise ValueError (
                    f"Duplicate primary key value {new_key}"
                    f"for table '{self.schema.name}'"
                )
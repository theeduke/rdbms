from core.schema.constraints import UniqueConstraint

class UniqueConstraintValidator:
    def __init__(self, table_schema):
        self.schema = table_schema
        self.unique_constraints = [
            c for c in table_schema.constraints()
            if isinstance(c, UniqueConstraint)
        ]

    def validate(self, new_row, existing_rows):
        for constraint in self.unique_constraints:
            columns = constraint.columns
            new_key = tuple(new_row.get(col) for col in columns)

            for row in existing_rows:
                existing_key = tuple(row.get(col) for col in columns)
                if new_key == existing_key:
                    raise ValueError(
                        f"Unique constraint violation on table "
                        f"'{self.schema.name}' for columns {columns}: {new_key}"
                    )

from core.schema.constraints import ForeignKeyConstraint

class ForeignKeyValidator:
    def __init__(self, table_schema):
        self.schema = table_schema
        self.foreign_keys = [
            c for c in table_schema.constraints()
            if isinstance(c, ForeignKeyConstraint)
        ]

    def validate(self, new_row, referenced_tables):
        """
        referenced_tables: dict[str, Table]
        """

        for fk in self.foreign_keys:
            # Use correct attribute name
            ref_table = referenced_tables.get(fk.referenced_table)

            if ref_table is None:
                raise ValueError(
                    f"Referenced table '{fk.referenced_table}' not available"
                )

            # Must be inside loop so fk is defined
            local_key = tuple(new_row.get(col) for col in fk.local_columns)

            found = False
            for row in ref_table.rows:
                ref_key = tuple(row.get(col) for col in fk.referenced_columns)
                if local_key == ref_key:
                    found = True
                    break

            if not found:
                raise ValueError(
                    f"Foreign key violation on table '{self.schema.name}': "
                    f"{local_key} not found in '{fk.referenced_table}'"
                )

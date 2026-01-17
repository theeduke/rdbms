
from core.table.row import Row

class RowValidator:
    def __init__(self, table_schema):
        self.schema = table_schema

    def validate(self, row):
        """
        row: Row or dict[str, Any]
        """

        # Convert Row -> dict safely
        if isinstance(row, Row):
            row_data = row.as_dict()
        elif isinstance(row, dict):
            row_data = row
        else:
            raise TypeError("RowValidator expects a Row or dict")

        #  Unknown columns
        for key in row_data.keys():
            if self.schema.get_column(key) is None:
                raise ValueError(
                    f"Unknown column '{key}' for table '{self.schema.name}'"
                )

        # Column-level validation
        for column in self.schema.columns():
            value = row_data.get(column.name)

            # null handling
            if value is None:
                if not column.nullable:
                    raise ValueError(f"Column '{column.name}' cannot be NULL")
                continue

            # datatype validation
            if not column.datatype.is_valid(value):
                raise ValueError(
                    f"Column '{column.name}': "
                    f"{column.datatype.error_message(value)}"
                )

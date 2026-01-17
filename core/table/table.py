from core.validation.row_validation import RowValidator
from core.validation.primary_key_validation import PrimaryKeyValidator
from core.validation.unique_validation import UniqueConstraintValidator
from core.validation.check_validation import CheckConstraintValidator
from core.validation.foreign_key_validation import ForeignKeyValidator
from core.table.row import Row
from core.schema.constraints import ForeignKeyConstraint

class Table:
    def __init__(self, schema):
        self.schema = schema
        self.rows = []
        
        #validators
        self.row_validator = RowValidator(schema)
        self.pk_validator = PrimaryKeyValidator(schema)
        self.unique_validator = UniqueConstraintValidator(schema)
        self.check_validator = CheckConstraintValidator(schema)
        self.fk_validator = ForeignKeyValidator(schema)
        
    def insert(self, row, referenced_tables=None):
        referenced_tables= referenced_tables or []
        #row-level validation
        self.row_validator.validate(row)
        #check constraints
        self.check_validator.validate(row)
        #primary key uniqueness
        self.pk_validator.validate(row, self.rows)
        #unique constraints
        self.unique_validator.validate(row, self.rows)
        #foreign keys
        self.fk_validator.validate(row, referenced_tables)
        self.rows.append(row)
        
    def update(
        self,
        where,
        new_values,
        *,
        referenced_tables=None,
        referencing_tables=None,
    ):
        """
        where: callable(Row) -> bool
        new_values: dict[str, Any]
        referenced_tables: tables this table references (for FK validation)
        referencing_tables: tables that reference this table (for FK protection)
        """

        referenced_tables = referenced_tables or {}
        referencing_tables = referencing_tables or []

        updated_rows = []
        replaced = False

        for row in self.rows:
            if not where(row):
                updated_rows.append(row)
                continue


            # 2. Create candidate row
            candidate_data = row.as_dict()
            candidate_data.update(new_values)
            new_row = Row(candidate_data)

            # FK protection (incoming references)
            self._handle_update_fk_effects(row, new_row, referencing_tables)
            
            #Validate candidate row
            self.row_validator.validate(new_row)
            self.check_validator.validate(new_row)

            # Exclude current row from uniqueness checks
            remaining_rows = [r for r in self.rows if r is not row]

            self.pk_validator.validate(new_row, remaining_rows)
            self.unique_validator.validate(new_row, remaining_rows)
            self.fk_validator.validate(new_row, referenced_tables)

            # Replace
            updated_rows.append(new_row)
            replaced = True

        if not replaced:
            return 0  # no rows updated

        self.rows = updated_rows
        return 1
    
    def _handle_update_fk_effects(self, old_row, new_row, referencing_tables):
        pk = self.schema.get_primary_key()
        if pk is None:
            return

        old_key = tuple(old_row.get(col) for col in pk.columns)
        new_key = tuple(new_row.get(col) for col in pk.columns)

        if old_key == new_key:
            return

        for table in referencing_tables:
            constraints = table.schema.constraints()
            if not constraints:
                continue

            for constraint in constraints:
                if (
                    isinstance(constraint, ForeignKeyConstraint)
                    and constraint.referenced_table == self.schema.name
                ):
                    if constraint.on_update == "RESTRICT":
                        for row in table.rows:
                            fk_value = tuple(row.get(c) for c in constraint.local_columns)
                            if fk_value == old_key:
                                raise ValueError(
                                    f"Cannot update '{self.schema.name}': "
                                    f"referenced by '{table.schema.name}'"
                                )

                    elif constraint.on_update == "CASCADE":
                        table._cascade_update_fk(
                            constraint,
                            old_key,
                            new_key,
                            referencing_tables,
                        )

    def _cascade_update_fk(
        self,
        constraint,
        old_key,
        new_key,
        referencing_tables,
    ):
        for row in self.rows:
            fk_value = tuple(row.get(c) for c in constraint.local_columns)
            if fk_value != old_key:
                continue

            updated = row.as_dict()
            for col, val in zip(constraint.local_columns, new_key):
                updated[col] = val

            # recursive update
            self.update(
                where=lambda r, r0=row: r is r0,
                new_values=updated,
                referencing_tables=referencing_tables,
            )


    def delete(self, where, *, referencing_tables=None):
        """
        where: callable(Row) -> bool
        referencing_tables: tables that reference this table (for FK protection)
        """

        referencing_tables = referencing_tables or []

        remaining_rows = []
        deleted_count = 0

        for row in self.rows:
            if not where(row):
                remaining_rows.append(row)
                continue

            # FK protection (incoming references)
            self._protect_delete_from_fk(row, referencing_tables)

            deleted_count += 1
            # row is intentionally dropped

        if deleted_count == 0:
            return 0

        self.rows = remaining_rows
        return deleted_count
    
    def _handle_delete_fk_effects(self, row, referencing_tables):
        pk = self.schema.get_primary_key()
        if pk is None:
            return

        key = tuple(row.get(col) for col in pk.columns)

        for table in referencing_tables:
            constraints = table.schema.constraints()
            if not constraints:
                continue

            for constraint in constraints:
                if (
                    isinstance(constraint, ForeignKeyConstraint)
                    and constraint.referenced_table == self.schema.name
                ):
                    if constraint.on_delete == "RESTRICT":
                        for ref_row in table.rows:
                            fk_value = tuple(
                                ref_row.get(col) for col in constraint.local_columns
                            )
                            if fk_value == key:
                                raise ValueError(
                                    f"Cannot delete from '{self.schema.name}': "
                                    f"referenced by '{table.schema.name}'"
                                )

                    elif constraint.on_delete == "CASCADE":
                        table._cascade_delete_fk(
                            constraint,
                            key,
                            referencing_tables,
                        )
    def _cascade_delete_fk(self, constraint, key, referencing_tables):
        self.delete(
            where=lambda row: tuple(
                row.get(col) for col in constraint.local_columns
            ) == key,
            referencing_tables=referencing_tables,
        )

from core.schema.constraints import (
    Constraint,
    PrimaryKeyConstraint,
    UniqueConstraint,
)


class TableSchema:
    def __init__(self, name, columns=None, constraints=None):
        self.name = name
        self._frozen = False

        # column registry
        self._columns = {}
        for column in (columns or []):
            if column.name in self._columns:
                raise ValueError(f"Duplicate column '{column.name}' in table '{name}'")
            self._columns[column.name] = column

        # constraint registry
        self._constraints = []
        if constraints:
            for constraint in constraints:
                self.add_constraint(constraint)

        # schema-level validation
        self._validate_constraints()

    def _ensure_not_finalized(self):
        if self._frozen:
            raise RuntimeError("Schema is finalized and cannot be modified")

    # introspection helpers
    def add_column(self, column):
        self._ensure_not_finalized()
        if column.name in self._columns:
            raise ValueError(f"Duplicate column '{column.name}' in table '{self.name}'")
        self._columns[column.name] = column

    def get_column(self, name):
        return self._columns.get(name)

    def columns(self):
        return list(self._columns.values())

    def constraints(self):
        return list(self._constraints)

    def get_primary_key(self):
        for constraint in self._constraints:
            if isinstance(constraint, PrimaryKeyConstraint):
                return constraint
        return None

    # constraint management
    def add_constraint(self, constraint):
        self._ensure_not_finalized()

        if not isinstance(constraint, Constraint):
            raise TypeError("Expected constraint instance")

        constraint.bind(self)
        self._constraints.append(constraint)

    # internal validation
    def _validate_constraints(self):
        primary_keys = []

        for constraint in self._constraints:
            # ensure referenced columns exist
            if hasattr(constraint, "columns"):
                for column_name in constraint.columns:
                    if column_name not in self._columns:
                        raise ValueError(
                            f"Constraint '{constraint.name}' references unknown column "
                            f"'{column_name}' in the table '{self.name}'"
                        )

            if isinstance(constraint, PrimaryKeyConstraint):
                primary_keys.append(constraint)

        # only one pk is allowed
        if len(primary_keys) > 1:
            raise ValueError(f"Table '{self.name}' has multiple primary keys")

        # primary key column can't be NULL
        if primary_keys:
            pk = primary_keys[0]
            for column_name in pk.columns:
                column = self._columns[column_name]
                if column.nullable:
                    raise ValueError(
                        f"Primary key column '{column_name}' cannot be nullable"
                    )

    def finalize(self):
        self._validate_constraints()
        self._frozen = True
        return self



from core.schema.constraints import CheckConstraint

class CheckConstraintValidator:
    def __init__(self, table_schema):
        self.schema = table_schema

        # correct spelling & attribute
        self.checks = [
            c for c in table_schema.constraints()
            if isinstance(c, CheckConstraint)
        ]

    def validate(self, new_row):
        for check in self.checks:
            try:
                result = check.predicate(new_row)
            except Exception as exc:
                raise ValueError(
                    f"Check constraint '{check.name}' raised error: {exc}"
                )

            if not result:
                raise ValueError(
                    f"Check constraint '{check.name}' violated for table '{self.schema.name}'"
                )

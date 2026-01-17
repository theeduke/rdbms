from core.table.row import Row


class Executor:
    def __init__(self, engine):
        self.engine = engine

    def execute(self, stmt):
        if stmt.__class__.__name__ == "CreateTable":
            return self.engine.create_table(stmt)

        if stmt.__class__.__name__ == "Insert":
            row = Row(stmt.values)
            self.engine.insert(stmt.table_name, row)
            return "OK"

        if stmt.__class__.__name__ == "Select":
            return self._select(stmt)

        if stmt.__class__.__name__ == "Update":
            return self._update(stmt)

        if stmt.__class__.__name__ == "Delete":
            return self._delete(stmt)

        raise ValueError("Unsupported statement")

    #  helpers

    def _select(self, stmt):
        table = self.engine.tables[stmt.table_name]
        rows = table.rows

        if stmt.where:
            key, val = next(iter(stmt.where.items()))
            rows = [r for r in rows if r.get(key) == val]

        return [r.as_dict() for r in rows]

    def _update(self, stmt):
        table = self.engine.tables[stmt.table_name]
        key, val = next(iter(stmt.where.items()))

        return table.update(
            where=lambda r: r.get(key) == val,
            new_values=stmt.values,
            referencing_tables=self.engine.tables.values(),
        )

    def _delete(self, stmt):
        table = self.engine.tables[stmt.table_name]
        key, val = next(iter(stmt.where.items()))

        return table.delete(
            where=lambda r: r.get(key) == val,
            referencing_tables=self.engine.tables.values(),
        )

import re
from core.query.ast import (
    CreateTable,
    Insert,
    Select,
    Update,
    Delete,
)


class Parser:
    def parse(self, sql: str):
        sql = sql.strip().rstrip(";")

        if sql.upper().startswith("CREATE TABLE"):
            return self._parse_create(sql)

        if sql.upper().startswith("INSERT INTO"):
            return self._parse_insert(sql)

        if sql.upper().startswith("SELECT"):
            return self._parse_select(sql)

        if sql.upper().startswith("UPDATE"):
            return self._parse_update(sql)

        if sql.upper().startswith("DELETE FROM"):
            return self._parse_delete(sql)

        raise ValueError("Unsupported SQL statement")

    #  helpers

    def _parse_create(self, sql):
        m = re.match(r"CREATE TABLE (\w+)\s*\((.+)\)", sql, re.I)
        if not m:
            raise ValueError("Invalid CREATE TABLE syntax")

        table, body = m.groups()
        columns = [c.strip() for c in body.split(",")]
        return CreateTable(table, columns)

    def _parse_insert(self, sql):
        m = re.match(
            r"INSERT INTO (\w+)\s*\((.+)\)\s*VALUES\s*\((.+)\)",
            sql,
            re.I,
        )
        if not m:
            raise ValueError("Invalid INSERT syntax")

        table, cols, vals = m.groups()
        columns = [c.strip() for c in cols.split(",")]
        values = [self._parse_value(v.strip()) for v in vals.split(",")]

        return Insert(table, dict(zip(columns, values)))

    def _parse_select(self, sql):
        m = re.match(
            r"SELECT \* FROM (\w+)(?: WHERE (.+))?",
            sql,
            re.I,
        )
        if not m:
            raise ValueError("Invalid SELECT syntax")

        table, where = m.groups()
        return Select(table, self._parse_where(where))

    def _parse_update(self, sql):
        m = re.match(
            r"UPDATE (\w+) SET (.+) WHERE (.+)",
            sql,
            re.I,
        )
        if not m:
            raise ValueError("Invalid UPDATE syntax")

        table, sets, where = m.groups()
        values = dict(
            s.split("=") for s in sets.replace(" ", "").split(",")
        )
        values = {k: self._parse_value(v) for k, v in values.items()}

        return Update(table, values, self._parse_where(where))

    def _parse_delete(self, sql):
        m = re.match(
            r"DELETE FROM (\w+) WHERE (.+)",
            sql,
            re.I,
        )
        if not m:
            raise ValueError("Invalid DELETE syntax")

        table, where = m.groups()
        return Delete(table, self._parse_where(where))

    def _parse_where(self, clause):
        if clause is None:
            return None

        key, value = clause.replace(" ", "").split("=")
        return {key: self._parse_value(value)}

    def _parse_value(self, v):
        if v.isdigit():
            return int(v)
        if v.startswith('"') and v.endswith('"'):
            return v[1:-1]
        return v

from core.table.table import Table
from core.query.parser import Parser
from core.query.executor import Executor


class Engine:
    def __init__(self):
        self.tables = {}   # table_name -> Table
        self.schemas = {}  # table_name -> TableSchema

        self.parser = Parser()
        self.executor = Executor(self)

    # ---------- schema management ----------

    def create_table(self, create_stmt):
        """
        create_stmt: CreateTable AST node
        Schema construction is intentionally delegated.
        """

        table_name = create_stmt.table_name

        if table_name in self.tables:
            raise ValueError(f"Table '{table_name}' already exists")

        # Schema creation is expected to be done externally
        # or via a helper (kept explicit for clarity)
        schema = self._build_schema(create_stmt)

        table = Table(schema)

        self.schemas[table_name] = schema
        self.tables[table_name] = table

        return f"Table '{table_name}' created"

    def _build_schema(self, create_stmt):
        """
        Minimal schema builder.
        Assumes columns are already validated at schema layer.
        """
        from core.schema.table_schema import TableSchema
        from core.schema.column import Column
        from core.datatypes.int_type import IntType
        from core.datatypes.text_type import TextType
        from core.datatypes.float_type import FloatType
        from core.datatypes.boolean_type import BooleanType

        schema = TableSchema(create_stmt.table_name)

        TYPE_MAP = {
            "INT": IntType(),
            "INTEGER": IntType(),
            "TEXT": TextType(),
            "FLOAT": FloatType(),
            "BOOLEAN": BooleanType(),
        }

        for col_def in create_stmt.columns:
            # Example: "id INT", "name TEXT"
            parts = col_def.split()
            if len(parts) < 2:
                raise ValueError(f"Invalid column definition: {col_def}")

            name = parts[0]
            type_name = parts[1].upper()

            if type_name not in TYPE_MAP:
                raise ValueError(f"Unsupported type: {type_name}")

            column = Column(
                name=name,
                datatype=TYPE_MAP[type_name],
                nullable=True,
            )

            schema.add_column(column)

        schema.finalize()
        return schema

    #  CRUD operations

    def insert(self, table_name, row):
        table = self._get_table(table_name)

        referenced_tables = self._referenced_tables(table)
        table.insert(row, referenced_tables=referenced_tables)

    def select(self, table_name, where=None):
        table = self._get_table(table_name)
        rows = table.rows

        if where:
            key, value = next(iter(where.items()))
            rows = [r for r in rows if r.get(key) == value]

        return [r.as_dict() for r in rows]

    def update(self, table_name, where, new_values):
        table = self._get_table(table_name)

        return table.update(
            where=where,
            new_values=new_values,
            referenced_tables=self._referenced_tables(table),
            referencing_tables=self._referencing_tables(table),
        )

    def delete(self, table_name, where):
        table = self._get_table(table_name)

        return table.delete(
            where=where,
            referencing_tables=self._referencing_tables(table),
        )

    # SQL entrypoint

    def execute(self, sql: str):
        """
        Main SQL execution entrypoint.
        Used by REPL and web app.
        """
        stmt = self.parser.parse(sql)
        return self.executor.execute(stmt)

    #  helpers

    def _get_table(self, table_name):
        if table_name not in self.tables:
            raise ValueError(f"Table '{table_name}' does not exist")
        return self.tables[table_name]

    def _referenced_tables(self, table):
        """
        Tables that THIS table references (outgoing FKs).
        """
        result = {}
        for constraint in table.schema.constraints():
            if hasattr(constraint, "referenced_table"):
                ref_name = constraint.referenced_table
                if ref_name in self.tables:
                    result[ref_name] = self.tables[ref_name]
        return result

    def _referencing_tables(self, table):
        """
        Tables that reference THIS table (incoming FKs).
        """
        result = []
        for other in self.tables.values():
            for constraint in other.schema.constraints():
                if (
                    hasattr(constraint, "referenced_table")
                    and constraint.referenced_table == table.schema.name
                ):
                    result.append(other)
        return result

from core.engine import Engine


class REPL:
    PROMPT = "rdbms> "

    def __init__(self):
        self.engine = Engine()

    def run(self):
        print("Simple RDBMS REPL")
        print("Type 'exit' or 'quit' to leave.")
        print()

        while True:
            try:
                command = input(self.PROMPT).strip()

                if not command:
                    continue

                if command.lower() in {"exit", "quit"}:
                    print("Goodbye.")
                    break

                result = self.engine.execute(command)

                if result is not None:
                    self._print_result(result)

            except KeyboardInterrupt:
                print("\nInterrupted. Type 'exit' to quit.")
            except Exception as e:
                print(f"Error: {e}")

    def _print_result(self, result):
        if isinstance(result, list):
            if not result:
                print("(0 rows)")
                return

            for row in result:
                print(row)
            print(f"({len(result)} rows)")
        else:
            print(result)

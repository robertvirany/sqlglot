from __future__ import annotations

from sqlglot import exp
from sqlglot.dialects.postgres import Postgres
from sqlglot.dialects.dialect import rename_func
from sqlglot.parser import build_coalesce


class Netezza(Postgres):
    """IBM Netezza SQL dialect."""

    class Parser(Postgres.Parser):
        FUNCTIONS = {
            **Postgres.Parser.FUNCTIONS,
            "NVL": lambda args: build_coalesce(args, is_nvl=True),
        }

    class Generator(Postgres.Generator):
        def coalesce_sql(self, expression: exp.Coalesce) -> str:
            func_name = "NVL" if expression.args.get("is_nvl") else "COALESCE"
            return rename_func(func_name)(self, expression)

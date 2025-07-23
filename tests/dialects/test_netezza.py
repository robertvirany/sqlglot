from tests.dialects.test_dialect import Validator


class TestNetezza(Validator):
    dialect = "netezza"

    def test_nvl(self):
        self.validate_all(
            "NVL(a, b)",
            write={
                "postgres": "COALESCE(a, b)",
                "netezza": "NVL(a, b)",
            },
        )

import unittest

from lane2_eod_roster import roster_target

LAKEBASE = {"LAKEBASE_HOST": "h", "LAKEBASE_DATABASE": "d", "LAKEBASE_USER": "u", "LAKEBASE_PASSWORD": "p"}


class RosterTargetTest(unittest.TestCase):
    def test_default_is_lakebase(self):
        self.assertEqual(roster_target(LAKEBASE), ((), {"host": "h", "dbname": "d", "user": "u", "password": "p",
                                                        "port": 5432, "sslmode": "require"}))

    def test_neon_uses_url(self):
        env = {"STEELTRAP_DB_BACKEND": "neon", "STEELTRAP_NEON_URL": "postgresql://n/db"}
        self.assertEqual(roster_target(env), (("postgresql://n/db",), {"sslmode": "require"}))

    def test_bad_flag_or_missing_url_fails(self):
        for env in ({**LAKEBASE, "STEELTRAP_DB_BACKEND": "databricks"}, {"STEELTRAP_DB_BACKEND": "neon"}, {}):
            with self.assertRaises(RuntimeError):
                roster_target(env)


if __name__ == "__main__":
    unittest.main()

import unittest

from legacy_mac_modder import parse_version, recommend


class CatalogTests(unittest.TestCase):
    def test_snow_leopard(self):
        rec = recommend(parse_version("10.6.8"))
        self.assertEqual(rec.safari, "Safari 5.1.10")
        self.assertIsNone(rec.discord)

    def test_high_sierra_has_last_known_discord(self):
        rec = recommend(parse_version("10.13.6"))
        self.assertEqual(rec.discord, "Discord 0.0.297")

    def test_newer_macos_falls_forward(self):
        rec = recommend(parse_version("13.0"))
        self.assertIn("current Discord", rec.discord)


if __name__ == "__main__":
    unittest.main()


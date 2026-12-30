import unittest

from phone_validation import is_valid_resale_price, validate_phone


KNOWN_CATEGORIES = {
    "brand": {"Apex", "Nova"},
    "segment": {"Budget", "Premium"},
    "processor": {"Basic", "Pro"},
}

VALID_PHONE = {
    "brand": "Apex",
    "segment": "Premium",
    "processor": "Pro",
    "ram_gb": 8,
    "storage_gb": 256,
    "age_years": 1.5,
    "battery_health_pct": 94,
    "condition": " like new ",
    "accessories_included": "yes",
}


class PhoneValidationTests(unittest.TestCase):
    def test_price_limits_exclude_nonpositive_and_over_cap_values(self):
        self.assertFalse(is_valid_resale_price(0))
        self.assertFalse(is_valid_resale_price(-1))
        self.assertFalse(is_valid_resale_price(250_001))
        self.assertTrue(is_valid_resale_price(250_000))

    def test_phone_values_are_normalized(self):
        phone = validate_phone(VALID_PHONE, KNOWN_CATEGORIES)

        self.assertEqual(phone["condition"], "Like New")
        self.assertEqual(phone["accessories_included"], "Yes")
        self.assertEqual(phone["age_years"], 1.5)

    def test_unknown_categories_are_rejected(self):
        phone = {**VALID_PHONE, "brand": "Unknown"}

        with self.assertRaisesRegex(ValueError, "Unsupported brand"):
            validate_phone(phone, KNOWN_CATEGORIES)

    def test_invalid_battery_health_is_rejected(self):
        phone = {**VALID_PHONE, "battery_health_pct": 101}

        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            validate_phone(phone, KNOWN_CATEGORIES)

    def test_missing_fields_are_reported(self):
        phone = {key: value for key, value in VALID_PHONE.items() if key != "processor"}

        with self.assertRaisesRegex(ValueError, "Missing phone fields: processor"):
            validate_phone(phone, KNOWN_CATEGORIES)


if __name__ == "__main__":
    unittest.main()

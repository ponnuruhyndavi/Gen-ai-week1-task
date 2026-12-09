import unittest
from validator import validate_response


class TestJSONValidation(unittest.TestCase):

    def test_valid_response(self):
        raw = '{"category":"library","reply":"Check the library notice."}'
        result = validate_response(raw)
        self.assertEqual(result["category"], "library")

    def test_invalid_category(self):
        raw = '{"category":"admin","reply":"Contact admin."}'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_empty_reply(self):
        raw = '{"category":"exams","reply":"   "}'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_malformed_json(self):
        raw = '{"category":"library","reply":'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_extra_key(self):
        raw = '{"category":"library","reply":"Check notice.","id":1}'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_missing_key(self):
        raw = '{"category":"library"}'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_wrong_data_type(self):
        raw = '{"category":"library","reply":123}'
        with self.assertRaises(ValueError):
            validate_response(raw)

    def test_wrong_top_level_type(self):
        raw = '["library","Check the notice"]'
        with self.assertRaises(ValueError):
            validate_response(raw)


if __name__ == "__main__":
    unittest.main()
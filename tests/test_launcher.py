import unittest

from launcher import _launch_options


class LauncherTests(unittest.TestCase):
    def test_native_option_uses_nano_by_default(self):
        self.assertEqual(_launch_options(["native"]), ("nano", True))
        self.assertEqual(_launch_options(["native", "turbo"]), ("turbo", True))

    def test_rejects_invalid_or_duplicate_model_options(self):
        with self.assertRaises(ValueError):
            _launch_options(["turbo", "nano"])
        with self.assertRaises(ValueError):
            _launch_options(["native", "native"])
        with self.assertRaises(ValueError):
            _launch_options(["other"])

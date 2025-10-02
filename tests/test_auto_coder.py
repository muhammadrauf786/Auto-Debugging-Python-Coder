import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

class TestAutoCoder(unittest.TestCase):
    def test_imports(self):
        import auto_coder
        self.assertTrue(hasattr(auto_coder, 'run_script'))
        self.assertTrue(hasattr(auto_coder, 'generate_code'))

if __name__ == '__main__':
    unittest.main()

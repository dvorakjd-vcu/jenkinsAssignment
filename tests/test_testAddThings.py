import unittest
import addThings

class TestAddThings(unittest.TestCase):
  def test_addThings(self):
    result = addThings.addThings(2, 2)
    self.assertEqual(result, 4)
if __name__ == '__main__':
    unittest.main()

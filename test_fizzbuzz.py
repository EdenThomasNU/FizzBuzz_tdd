import unittest     
from fizzbuzz import fizzbuzz 

class TestFizzBuzz(unittest.TestCase):

    def test_number_not_divisible(self):
        self.assertEqual(fizzbuzz(1), 1)
        self.assertEqual(fizzbuzz(2), 2)

    def test_number_divisible_by_3(self):
        self.assertEqual(fizzbuzz(3), "Fizz")
        self.assertEqual(fizzbuzz(6), "Fizz")

    def test_number_divisible_by_5(self):
        self.assertEqual(fizzbuzz(5), "Buzz")
        self.assertEqual(fizzbuzz(10), "Buzz")
    
    def test_number_divisible_by_3_and_5(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")
        self.assertEqual(fizzbuzz(30), "FizzBuzz")

if __name__ == "__main__":
    unittest.main()
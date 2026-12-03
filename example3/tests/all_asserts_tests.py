import unittest

SERVER = "localdomain.com"

class AllAssertsTests(unittest.TestCase):

    def test_assert_equal(self):
        self.assertEqual(10, 10)
        self.assertEqual("Hello", "Hello")
    
    def test_assert_true_or_false(self):
        self.assertTrue(True)
        self.assertFalse(False)
    
    def test_assert_raises(self):
        with self.assertRaises(ValueError):
            int("im-not-a-number")
    
    def test_assert_in(self):
        self.assertIn(10, [2, 4, 5, 10])
        self.assertNotIn(5, [2, 4, 10])
    
    def test_assert_dicts(self):
        # This maybe can be a database get data function
        user = {"first_name": "Juan", "last_name": "Lozano"}
        self.assertDictEqual(
            {"first_name": "Juan", "last_name": "Lozano"},
            user
        )

    @unittest.skip("Feature not implemented yet")
    def test_skip(self):
        self.assertEqual("hello", "bye")
    
    @unittest.skipIf(SERVER == "localdomain.com", "Because its running locally")
    def test_skip_if(self):
        self.assertEqual(100, 100)
    
    @unittest.expectedFailure
    def test_expected_failuer(self):
        self.assertEqual(100, 200)

from django.test import TestCase

# Create your tests here.
class SampleTodoTestCase(TestCase):
    def test_sample_todo(self):
        self.assertEqual(1 + 2, 3)

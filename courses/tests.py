
from django.test import TestCase
from .models import Course


class CourseModelTest(TestCase):
    def test_course_creation(self):
        course = Course.objects.create(
            title="Python",
            description="Python basics",
            instructor="Test Teacher",
            capacity=20,
            fee=0,
            schedule="Saturday"
        )
        self.assertEqual(str(course), "Python")

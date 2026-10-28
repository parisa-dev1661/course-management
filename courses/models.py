
# Create your models here.

from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    instructor = models.CharField(max_length=100)
    capacity = models.PositiveIntegerField()
    fee = models.PositiveIntegerField(default=0)
    schedule = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class CourseSession(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='sessions'
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateTimeField()
    duration = models.PositiveIntegerField(default=60)

    def __str__(self):
        return f"{self.course.title} - {self.title}"

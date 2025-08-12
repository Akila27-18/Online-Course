from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.signals import pre_delete
from django.dispatch import receiver

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('instructor', 'Instructor'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

class Progress(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='progress')
    course_name = models.CharField(max_length=100)
    completion_percent = models.PositiveIntegerField(default=0)

# Delete all progress when StudentProfile is deleted
@receiver(pre_delete, sender=StudentProfile)
def delete_progress_on_student_delete(sender, instance, **kwargs):
    instance.progress.all().delete()

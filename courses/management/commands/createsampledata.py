from django.core.management.base import BaseCommand
from courses.models import User, Progress

class Command(BaseCommand):
    help = 'Create sample users and progress data'

    def handle(self, *args, **kwargs):
        if not User.objects.exists():
            student = User.objects.create_user(username='alice', password='testpass', role='student')
            Progress.objects.create(student=student.studentprofile, course_name='Python Basics', completion_percent=45)
            Progress.objects.create(student=student.studentprofile, course_name='Data Science 101', completion_percent=80)

            instructor = User.objects.create_user(username='bob', password='testpass', role='instructor')

            self.stdout.write(self.style.SUCCESS('Sample data created.'))
        else:
            self.stdout.write('Data already exists.')

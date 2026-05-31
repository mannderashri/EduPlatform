"""
Management command to setup sample data for testing
Usage: python manage.py setup_sample_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import Department, Authority, Professor, Student


class Command(BaseCommand):
    help = 'Setup sample data for testing'

    def handle(self, *args, **options):
        self.stdout.write('Setting up sample data...')
        
        # Create departments
        departments_data = [
            'Computer Science',
            'Information Technology',
            'Electronics',
            'Electrical',
            'Mechanical',
            'Civil',
            'Biotechnology',
        ]
        
        departments = {}
        for dept_name in departments_data:
            dept, created = Department.objects.get_or_create(name=dept_name)
            departments[dept_name] = dept
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created department: {dept_name}'))
        
        # Create sample Authority user
        auth_user, created = User.objects.get_or_create(
            username='authority1',
            defaults={'email': 'authority@eduplatform.com'}
        )
        if created:
            auth_user.set_password('authority123')
            auth_user.save()
        
        authority, created = Authority.objects.get_or_create(
            user=auth_user,
            defaults={
                'username': 'authority1',
                'email': 'authority@eduplatform.com'
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('Created Authority user'))
        
        # Create sample Professor users
        professors_data = [
            {'username': 'prof1', 'email': 'rajesh.sharma@eduplatform.com', 'dept': 'Computer Science'},
            {'username': 'prof2', 'email': 'meera.patel@eduplatform.com', 'dept': 'Information Technology'},
        ]
        
        for prof_data in professors_data:
            prof_user, created = User.objects.get_or_create(
                username=prof_data['username'],
                defaults={'email': prof_data['email']}
            )
            if created:
                prof_user.set_password('professor123')
                prof_user.save()
            
            professor, created = Professor.objects.get_or_create(
                user=prof_user,
                defaults={
                    'username': prof_data['username'],
                    'email': prof_data['email'],
                    'department': departments.get(prof_data['dept'])
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created Professor: {prof_data['username']}"))
        
        # Create sample Student users
        students_data = [
            {'username': 'student1', 'email': 'aman.patel@eduplatform.com', 'dept': 'Computer Science'},
            {'username': 'student2', 'email': 'priya.shah@eduplatform.com', 'dept': 'Information Technology'},
        ]
        
        for student_data in students_data:
            stud_user, created = User.objects.get_or_create(
                username=student_data['username'],
                defaults={'email': student_data['email']}
            )
            if created:
                stud_user.set_password('student123')
                stud_user.save()
            
            student, created = Student.objects.get_or_create(
                user=stud_user,
                defaults={
                    'username': student_data['username'],
                    'email': student_data['email'],
                    'department': departments.get(student_data['dept'])
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created Student: {student_data['username']}"))
        
        self.stdout.write(self.style.SUCCESS('\nSample data setup completed!'))
        self.stdout.write('\nSample Login Credentials:')
        self.stdout.write('  Authority: username=authority1, password=authority123')
        self.stdout.write('  Professor: username=prof1 or prof2, password=professor123')
        self.stdout.write('  Student: username=student1 or student2, password=student123')


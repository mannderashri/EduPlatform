"""
Create sample users for testing EduPlatform
Run: python manage.py shell < create_sample_users.py
"""

from django.contrib.auth.models import User
from accounts.models import Department, Authority, Professor, Student

# Create departments
print("Creating departments...")
cs_dept, _ = Department.objects.get_or_create(name="Computer Science")
it_dept, _ = Department.objects.get_or_create(name="Information Technology")
print("✓ Departments created")

# Create Authority User
print("\nCreating Authority user...")
auth_user, created = User.objects.get_or_create(
    username='authority1',
    defaults={
        'email': 'authority@edu.com',
        'first_name': 'Admin',
        'last_name': 'Authority'
    }
)
if created:
    auth_user.set_password('auth123')
    auth_user.save()
    print(f"✓ User created: {auth_user.username}")

authority, created = Authority.objects.get_or_create(
    user=auth_user,
    defaults={
        'name': 'Admin Authority',
        'email': 'authority@edu.com',
        'designation': 'Head of Institution'
    }
)
print(f"✓ Authority profile created: {authority.name}")

# Create Professor User
print("\nCreating Professor user...")
prof_user, created = User.objects.get_or_create(
    username='prof1',
    defaults={
        'email': 'prof1@edu.com',
        'first_name': 'John',
        'last_name': 'Professor'
    }
)
if created:
    prof_user.set_password('prof123')
    prof_user.save()
    print(f"✓ User created: {prof_user.username}")

professor, created = Professor.objects.get_or_create(
    user=prof_user,
    defaults={
        'name': 'John Professor',
        'email': 'prof1@edu.com',
        'department': cs_dept,
        'subject': 'Computer Science',
        'authority': authority
    }
)
print(f"✓ Professor profile created: {professor.name}")

# Create Student User
print("\nCreating Student user...")
stud_user, created = User.objects.get_or_create(
    username='student1',
    defaults={
        'email': 'student1@edu.com',
        'first_name': 'Alice',
        'last_name': 'Student'
    }
)
if created:
    stud_user.set_password('stud123')
    stud_user.save()
    print(f"✓ User created: {stud_user.username}")

student, created = Student.objects.get_or_create(
    user=stud_user,
    defaults={
        'name': 'Alice Student',
        'email': 'student1@edu.com',
        'department': cs_dept,
        'class_name': 'CS-2024',
        'professor': professor,
        'authority': authority
    }
)
print(f"✓ Student profile created: {student.name}")

print("\n" + "="*60)
print("SAMPLE USERS CREATED SUCCESSFULLY!")
print("="*60)
print("\n📋 LOGIN CREDENTIALS:\n")
print("AUTHORITY:")
print("  Username: authority1")
print("  Password: auth123")
print("  Department: N/A\n")
print("PROFESSOR:")
print("  Username: prof1")
print("  Password: prof123")
print("  Department: Computer Science (REQUIRED)\n")
print("STUDENT:")
print("  Username: student1")
print("  Password: stud123")
print("  Department: Computer Science (REQUIRED)\n")
print("="*60)

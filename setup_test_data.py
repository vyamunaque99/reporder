import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "main.settings")
django.setup()

from django.contrib.auth.models import User, Group
from reporder.models import Repository

# Create Tech Lead group
tech_lead_group, created = Group.objects.get_or_create(name='Tech Lead')

# Create superuser / tech lead
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    admin.groups.add(tech_lead_group)

# Create regular developer
if not User.objects.filter(username='dev1').exists():
    User.objects.create_user('dev1', 'dev1@example.com', 'dev1')

# Create a sample repository
if not Repository.objects.exists():
    Repository.objects.create(name='Sample Repo', url='https://github.com/example/sample')

print("Test data setup complete.")

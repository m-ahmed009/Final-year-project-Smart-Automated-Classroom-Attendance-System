import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SACAS.settings')
django.setup()

from UMS.models import CustomUser

try:
    if not CustomUser.objects.filter(username='admin').exists():
        CustomUser.objects.create_superuser(
            username='admin',
            email='admin@sacas.com',
            password='admin'
        )
        print("✅ Superuser created successfully! Username: admin | Password: admin")
    else:
        print("⚠️ Superuser 'admin' already exists.")
except Exception as e:
    print(f"❌ Error creating superuser: {e}")

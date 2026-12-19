import os
import django
import uuid

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SACAS.settings')
django.setup()

from UMS.models import University, Campus, Department, Program

def generate_id(prefix):
    return f"{prefix}_{str(uuid.uuid4())[:8].upper()}"

def seed():
    print("Starting database seeder...")

    # 1. Ensure a Campus exists (Assuming ID 1 exists based on your screenshot)
    # If not, it will create one to satisfy foreign key constraints
    uni, _ = University.objects.get_or_create(
        id=1,
        defaults={
            'uni_id': 'UNI_001',
            'name': 'Default University',
            'location': 'Karachi'
        }
    )
    
    campus, _ = Campus.objects.get_or_create(
        id=1,
        defaults={
            'campus_id': 'CMP_001',
            'university': uni,
            'name': 'Main Campus',
            'location': 'Karachi',
            'address': 'Main Address'
        }
    )

    # Cleaned data list (removed acronyms from the first 3 to match your existing DB exactly)
    data = {
        "Faculty of Engineering, Sciences & Technology (FEST)": {
            "desc": "FEST",
            "programs": [
                "BS Computer Science",          # Already in DB
                "BS Software Engineering",      # Already in DB
                "BS Artificial Intelligence",   # Already in DB
                "BS Data Science",
                "BS Cyber Security",
                "BS Electrical Engineering (BSEE)",
                "BS Computer Engineering",
                "BS Mathematics",
                "BS Physics"
            ]
        },
        "Faculty of Media Sciences (FMS)": {
            "desc": "FMS",
            "programs": [
                "BS Media Studies",
                "BS Film & TV Production",
                "BS Animation & Visual Effects",
                "BS Communication & Media Studies",
                "BS Advertising"
            ]
        },
        "Faculty of Business Administration": {
            "desc": "FBA",
            "programs": [
                "BBA (Bachelor of Business Administration)",
                "BS Accounting & Finance",
                "BS Marketing",
                "BS Human Resource Management",
                "BS Entrepreneurship",
                "MBA"
            ]
        },
        "Department of Allied Health Sciences": {
            "desc": "DOAS",
            "programs": [
                "BS Medical Laboratory Technology (MLT)",
                "Doctor of Physical Therapy (DPT)",
                "BS Radiology Technology",
                "BS Nutrition & Dietetics"
            ]
        },
        "Faculty of Education and Social Sciences": {
            "desc": "FDASS",
            "programs": [
                "BS Education",
                "BS Psychology",
                "BS Sociology",
                "BS International Relations"
            ]
        }
    }

    for dep_name, dep_info in data.items():
        # Get or Create Department
        # The names in the dictionary exactly match your screenshot
        department, created = Department.objects.get_or_create(
            name=dep_name,
            defaults={
                'department_id': generate_id('DEP'),
                'campus': campus,
                'description': dep_info['desc']
            }
        )
        if created:
            print(f"Created Department: {dep_name}")
        else:
            print(f"Found Department: {dep_name}")

        # Seed Programs
        for prog_name in dep_info['programs']:
            # Assign logical defaults
            degree_type = 'Masters' if 'MBA' in prog_name else 'Bachelors'
            duration = 2 if 'MBA' in prog_name else (5 if 'DPT' in prog_name else 4)
            credits = 66 if 'MBA' in prog_name else 130
            
            # Use get_or_create so existing ones are untouched
            program, p_created = Program.objects.get_or_create(
                name=prog_name,
                department=department,
                defaults={
                    'program_id': generate_id('PG'),
                    'duration_year': duration,
                    'total_credits': credits,
                    'degree_type': degree_type,
                    'program_description': prog_name
                }
            )
            if p_created:
                print(f"  --> Added Program: {prog_name}")
            else:
                print(f"  --> Already Exists: {prog_name}")

    print("\n✅ All data seeded successfully! Existing data was untouched.")

if __name__ == '__main__':
    seed()

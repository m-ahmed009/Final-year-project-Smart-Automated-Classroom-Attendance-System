import os
import django
import uuid

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SACAS.settings')
django.setup()

from UMS.models import Program, Course

def generate_id(prefix):
    return f"{prefix}_{str(uuid.uuid4())[:8].upper()}"

def seed_courses():
    print("Starting Course Seeder...\n")
    
    courses_data = {
        "BS Computer Science": {
            "Semester 1": ["Programming Fundamentals", "ICT / Intro to Computing", "Calculus I", "English Composition", "Islamiat"],
            "Semester 2": ["Object Oriented Programming", "Discrete Structures", "Linear Algebra", "Communication Skills", "Pakistan Studies"],
            "Semester 3": ["Data Structures", "Digital Logic Design", "Probability & Statistics", "Software Engineering", "Technical Writing"],
            "Semester 4": ["Database Systems", "Operating Systems", "Computer Organization", "Human Computer Interaction", "Elective"],
            "Semester 5": ["Computer Networks", "Theory of Automata", "Artificial Intelligence", "Software Design & Architecture", "Elective"],
            "Semester 6": ["Machine Learning", "Information Security", "Web Development", "Parallel & Distributed Computing", "Elective"],
            "Semester 7": ["Final Year Project I", "Cloud Computing", "Mobile App Development", "Professional Practices"],
            "Semester 8": ["Final Year Project II", "Internship", "Advanced Electives"]
        },
        "BS Artificial Intelligence": {
            "Semester 1": ["Programming Fundamentals", "Calculus I", "English", "Islamiat", "ICT"],
            "Semester 2": ["OOP", "Linear Algebra", "Discrete Structures", "Communication Skills", "Pakistan Studies"],
            "Semester 3": ["Data Structures", "Probability & Statistics", "AI Fundamentals", "Software Engineering"],
            "Semester 4": ["Database Systems", "Machine Learning", "Knowledge Representation", "Computer Organization"],
            "Semester 5": ["Deep Learning", "Computer Vision", "Natural Language Processing", "Data Mining"],
            "Semester 6": ["Reinforcement Learning", "Big Data Analytics", "Robotics Basics", "AI Ethics"],
            "Semester 7": ["Final Year Project I", "Advanced AI Electives", "Cloud AI"],
            "Semester 8": ["Final Year Project II", "Internship"]
        }
    }

    for program_name, semesters in courses_data.items():
        try:
            program = Program.objects.get(name=program_name)
            print(f"--- Seeding courses for {program_name} ---")
        except Program.DoesNotExist:
            print(f"❌ Error: Program '{program_name}' not found. Please run seed_data.py first.")
            continue
            
        for semester, course_list in semesters.items():
            for course_name in course_list:
                # Setting 3 credits as standard for most university courses
                # and saving the semester info in the description field
                course, created = Course.objects.get_or_create(
                    name=course_name,
                    program=program,
                    defaults={
                        'course_id': generate_id('CRS'),
                        'course_description': f"This course is part of the {semester} curriculum.",
                        'credits': 3 
                    }
                )
                if created:
                    print(f"  [Added] {course_name} ({semester})")
                else:
                    print(f"  [Exists] {course_name}")
        print()

    print("✅ Course Seeding Complete! All courses have been inserted into the database safely.")

if __name__ == '__main__':
    seed_courses()

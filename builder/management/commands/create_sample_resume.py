"""
Management command to create a sample resume with Ahsan Zubair's data.
Usage: python manage.py create_sample_resume <username>
"""
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from builder.models import Resume, Education, Experience, Skill, ResumeSkill, Project, Certification, Language
from datetime import datetime


class Command(BaseCommand):
    help = 'Creates a sample resume with Ahsan Zubair\'s data'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str, help='Username to create the resume for')

    def handle(self, *args, **options):
        username = options['username']
        
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise CommandError(f'User "{username}" does not exist. Please create the user first.')

        # Create or get resume
        resume, created = Resume.objects.get_or_create(
            user=user,
            title='Ahsan Zubair - Full Stack Developer',
            defaults={
                'full_name': 'Ahsan Zubair',
                'professional_title': 'Full Stack Developer & Team Lead',
                'email': 'ahsanzubair143@gmail.com',
                'phone': '+92 321 8343276',
                'address': 'Gujranwala, Pakistan',
                'summary': 'A dedicated and dynamic professional with a diverse background in full-stack web development, team leadership, and accounting. Seeking a challenging role to leverage my technical expertise in Python, Django, and React.js, along with my strong analytical and problem-solving skills, to contribute to innovative projects and deliver exceptional results.',
                'template': 'professional',
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created resume: {resume.title}'))
        else:
            self.stdout.write(self.style.WARNING(f'Resume already exists. Updating...'))
            resume.full_name = 'Ahsan Zubair'
            resume.professional_title = 'Full Stack Developer & Team Lead'
            resume.email = 'ahsanzubair143@gmail.com'
            resume.phone = '+92 321 8343276'
            resume.address = 'Gujranwala, Pakistan'
            resume.summary = 'A dedicated and dynamic professional with a diverse background in full-stack web development, team leadership, and accounting. Seeking a challenging role to leverage my technical expertise in Python, Django, and React.js, along with my strong analytical and problem-solving skills, to contribute to innovative projects and deliver exceptional results.'
            resume.save()

        # Clear existing data
        resume.experiences.all().delete()
        resume.educations.all().delete()
        resume.resume_skills.all().delete()
        resume.projects.all().delete()
        resume.certifications.all().delete()
        resume.languages.all().delete()

        # Add Experiences
        experiences = [
            {
                'company': 'Devvorld',
                'position': 'Development Team Lead',
                'start_date': datetime(2024, 1, 1),
                'is_current': True,
                'description': 'Lead a development team in designing and implementing software solutions.\nUtilize expertise in Python, Django, and other modern technologies to drive project success.\nOversee project timelines, code quality, and team mentorship in an on-site environment.',
                'order': 0,
            },
            {
                'company': 'The IT Skills',
                'position': 'Full Stack Developer',
                'start_date': datetime(2022, 10, 1),
                'end_date': datetime(2023, 12, 31),
                'description': 'Developed and maintained full-stack applications using Python, Pandas, and related technologies.\nWorked in a hybrid model, collaborating effectively with both remote and on-site teams.',
                'order': 1,
            },
            {
                'company': 'Softix Technologies',
                'position': 'Back End Developer',
                'start_date': datetime(2021, 9, 1),
                'end_date': datetime(2022, 10, 31),
                'description': 'Specialized in back-end development using Python and Django.\nBuilt robust server-side logic and maintained database architecture.',
                'order': 2,
            },
            {
                'company': 'Adroit Light Solutions',
                'position': 'Senior Frontend Developer',
                'start_date': datetime(2021, 3, 1),
                'end_date': datetime(2021, 9, 30),
                'description': 'Focused on front-end development using React.js and other modern frameworks.\nLed the creation of responsive and high-performance user interfaces.',
                'order': 3,
            },
            {
                'company': 'Spade Technologies',
                'position': 'Frontend Developer',
                'start_date': datetime(2020, 10, 1),
                'end_date': datetime(2021, 3, 31),
                'description': 'Developed front-end components using HTML, CSS, and JavaScript.\nContributed to the design and implementation of user-facing features.',
                'order': 4,
            },
            {
                'company': 'Spade Technologies',
                'position': 'WordPress Developer',
                'start_date': datetime(2020, 8, 1),
                'end_date': datetime(2020, 10, 31),
                'description': 'Designed and developed websites using WordPress, HTML, and CSS.\nCustomized themes and plugins to meet client requirements.',
                'order': 5,
            },
            {
                'company': 'Zubair Engineering Company (Z.E.C.O)',
                'position': 'Accountant',
                'description': 'Managed company ledgers, invoice processing, and payroll.\nPrepared financial statements, handled sales tax calculations, and maintained historical financial records.',
                'order': 6,
            },
            {
                'company': 'Urban Unit (Govt. of Punjab)',
                'position': 'Data Entry Operator',
                'description': 'Performed accurate data entry into proprietary software from physical registers.\nGenerated Excel reports, calculated property tax, and managed data uploads.',
                'order': 7,
            },
            {
                'company': 'Tariq Engineering Works (T.E.W)',
                'position': 'Accountant',
                'description': 'Handled invoicing, ledger management, and product quotations.\nPrepared salary sheets and managed gate passes for the marketing department.',
                'order': 8,
            },
        ]

        for exp_data in experiences:
            Experience.objects.create(resume=resume, **exp_data)

        # Add Education
        educations = [
            {
                'institution': 'Punjab College Kangniwala',
                'degree': 'Bachelor of Commerce (B.Com)',
                'field_of_study': 'Commerce',
                'order': 0,
            },
            {
                'institution': 'Millat Science College',
                'degree': 'Intermediate in Commerce (I.Com)',
                'field_of_study': 'Commerce',
                'order': 1,
            },
            {
                'institution': 'Govt P.B Model High School',
                'degree': 'Matriculation',
                'order': 2,
            },
        ]

        for edu_data in educations:
            Education.objects.create(resume=resume, **edu_data)

        # Add Skills
        skills_list = [
            'Python', 'JavaScript', 'HTML', 'CSS', 'Django', 'React.js', 
            'Pandas', 'WordPress', 'Front-End Development', 'Back-End Development',
            'Full-Stack Development', 'Photoshop', 'Office Management',
            'Windows Installation', 'Driver Installation', 'Internet Browsing',
            'English Typing', 'Urdu Typing'
        ]

        for skill_name in skills_list:
            skill, _ = Skill.objects.get_or_create(name=skill_name)
            ResumeSkill.objects.get_or_create(resume=resume, skill=skill)

        # Add Certifications/Trainings
        trainings = [
            {
                'name': 'Office Management',
                'order': 0,
            },
            {
                'name': 'English & Urdu Typing',
                'order': 1,
            },
            {
                'name': 'Internet Browsing',
                'order': 2,
            },
            {
                'name': 'Windows Installation',
                'order': 3,
            },
            {
                'name': 'Driver Installation',
                'order': 4,
            },
            {
                'name': 'Photoshop',
                'order': 5,
            },
            {
                'name': 'Smart Business',
                'order': 6,
            },
        ]

        for cert_data in trainings:
            Certification.objects.create(resume=resume, **cert_data)

        self.stdout.write(self.style.SUCCESS(f'Successfully created/updated resume with all data!'))
        self.stdout.write(self.style.SUCCESS(f'Resume ID: {resume.pk}'))
        self.stdout.write(self.style.SUCCESS(f'You can now view it at: /resume/{resume.pk}/'))


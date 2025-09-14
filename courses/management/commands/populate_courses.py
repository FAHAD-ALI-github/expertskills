from django.core.management.base import BaseCommand
from courses.models import Course
from django.core.files.base import ContentFile
import requests

class Command(BaseCommand):
    help = 'Populate database with real-world sample courses'

    def handle(self, *args, **options):
        courses_data = [
            {
                'title': 'AI & Machine Learning',
                'description': 'Learn Artificial Intelligence and Machine Learning concepts with practical projects.',
                'short_description': 'Master AI and ML fundamentals with real-world applications.',
                'duration': '12 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=5NgNicANyqM',
                'learning_objectives': 'Supervised Learning\nUnsupervised Learning\nNeural Networks\nModel Deployment',
                'skill_level': 'Intermediate',
                'lectures_count': 60,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/ai/600/400',
            },
            {
                'title': 'Mobile App Development',
                'description': 'Learn to build mobile apps with Flutter and React Native.',
                'short_description': 'Build cross-platform mobile apps with modern frameworks.',
                'duration': '10 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=1gDhl4leEzA',
                'learning_objectives': 'Flutter Basics\nReact Native\nApp Deployment\nMobile UI/UX',
                'skill_level': 'Beginner',
                'lectures_count': 50,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/mobile/600/400',
            },
            {
                'title': 'Website Development',
                'description': 'Learn to build websites using HTML, CSS, and JavaScript.',
                'short_description': 'Step into web development with frontend essentials.',
                'duration': '8 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=G3e-cpL7ofc',
                'learning_objectives': 'HTML\nCSS\nJavaScript\nResponsive Design',
                'skill_level': 'Beginner',
                'lectures_count': 40,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/web/600/400',
            },
            {
                'title': 'Full Stack Web Development',
                'description': 'Become a full stack developer with Node.js, Express, React, and MongoDB.',
                'short_description': 'Learn to build complete web apps from frontend to backend.',
                'duration': '16 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=Oe421EPjeBE',
                'learning_objectives': 'Node.js\nExpress\nReact\nMongoDB',
                'skill_level': 'Intermediate',
                'lectures_count': 80,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/fullstack/600/400',
            },
            {
                'title': 'Data Science',
                'description': 'Learn data analysis, visualization, and machine learning using Python.',
                'short_description': 'Master data science with Python, Pandas, and Scikit-learn.',
                'duration': '12 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=ua-CiDNNj30',
                'learning_objectives': 'Data Cleaning\nVisualization\nML Models\nPandas & NumPy',
                'skill_level': 'Intermediate',
                'lectures_count': 65,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/datasci/600/400',
            },
            {
                'title': 'Google Cloud Fundamentals',
                'description': 'Introduction to Google Cloud Platform services and architecture.',
                'short_description': 'Get started with cloud computing using Google Cloud.',
                'duration': '6 weeks',
                'youtube_link': 'https://www.youtube.com/watch?v=jpno8FSqpc8',
                'learning_objectives': 'Cloud Basics\nCompute Engine\nCloud Storage\nBigQuery',
                'skill_level': 'Beginner',
                'lectures_count': 30,
                'is_free': True,
                'image_url': 'https://picsum.photos/seed/cloud/600/400',
            }
        ]

        for data in courses_data:
            course, created = Course.objects.get_or_create(
                title=data['title'],
                defaults={k: v for k, v in data.items() if k != 'image_url'}
            )
            if created:
                # download and save image
                response = requests.get(data['image_url'])
                if response.status_code == 200:
                    course.picture.save(f"{course.slug}.jpg", ContentFile(response.content), save=True)
                self.stdout.write(self.style.SUCCESS(f"Created course: {course.title}"))
            else:
                self.stdout.write(self.style.WARNING(f"Course already exists: {course.title}"))

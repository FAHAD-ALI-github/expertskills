from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from .models import Course, User, ContactMessage
from .forms import CustomUserCreationForm, ContactForm
from django.contrib.auth import logout


def home(request):
    """Home page view"""
    # Get featured/popular courses (first 6)
    popular_courses = Course.objects.all()[:6]
    
    context = {
        'popular_courses': popular_courses,
        'team_members': [
            {'name': 'Fahad Ali', 'position': 'Project Manager'},
            {'name': 'Wajiha Javed', 'position': 'Manager Business Development'},
            {'name': 'Arslan Ashraf', 'position': 'Hardware & Network Support'},
            {'name': 'Minahil Khalid', 'position': 'Support Specialist'},
        ]
    }
    return render(request, 'home.html', context)

def all_courses(request):
    """All courses page view"""
    courses = Course.objects.all()
    search_query = request.GET.get('search', '')
    
    if search_query:
        courses = courses.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    context = {
        'courses': courses,
        'search_query': search_query,
    }
    return render(request, 'all_courses.html', context)

def course_detail(request, slug):
    """Individual course detail view"""
    course = get_object_or_404(Course, slug=slug)
    is_enrolled = False
    recommended_courses = Course.objects.exclude(id=course.id)[:6]
    
    if request.user.is_authenticated:
        is_enrolled = course.enrolled_students.filter(id=request.user.id).exists()
    
    context = {
        'course': course,
        'is_enrolled': is_enrolled,
        'recommended_courses': recommended_courses,
    }
    return render(request, 'course_detail.html', context)

@login_required
@require_POST
def enroll_course(request, slug):
    """Enroll user in a course"""
    course = get_object_or_404(Course, slug=slug)
    
    if not course.enrolled_students.filter(id=request.user.id).exists():
        course.enrolled_students.add(request.user)
        messages.success(request, f'Successfully enrolled in {course.title}!')
    else:
        messages.info(request, f'You are already enrolled in {course.title}.')
    
    return redirect('course_detail', slug=slug)

def signup_view(request):
    """User registration view"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'registration/signup.html', {'form': form})

def contact_view(request):
    """Contact form view"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('home')
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})

@login_required
def user_dashboard(request):
    """User dashboard showing enrolled courses"""
    enrolled_courses = request.user.enrolled_courses.all()
    context = {
        'enrolled_courses': enrolled_courses,
    }
    return render(request, 'user_dashboard.html', context)


def logout_view(request):
    """Log out the current user"""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('home')

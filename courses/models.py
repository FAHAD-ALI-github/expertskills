from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class User(AbstractUser):
    name = models.CharField(max_length=100, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    institution = models.CharField(max_length=200, blank=True, 
                                 verbose_name="School/College/University")
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.username

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=300, 
                                       help_text="Brief description for course cards")
    picture = models.ImageField(upload_to='course_images/', 
                               verbose_name="Course Image")
    duration = models.CharField(max_length=50, 
                               help_text="e.g., '8 weeks', '3 months'")
    youtube_link = models.URLField(verbose_name="YouTube Course Link")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=5.0)
    total_ratings = models.PositiveIntegerField(default=0)
    updated_date = models.DateField(auto_now=True)
    is_free = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    slug = models.SlugField(unique=True, blank=True)
    
    # Many-to-many relationship for enrolled students
    enrolled_students = models.ManyToManyField(User, blank=True, 
                                             related_name='enrolled_courses')
    
    # What students will learn
    learning_objectives = models.TextField(help_text="List learning objectives (one per line)")
    skill_level = models.CharField(max_length=50, default="Beginner",
                                 choices=[
                                     ('Beginner', 'Beginner'),
                                     ('Intermediate', 'Intermediate'),
                                     ('Advanced', 'Advanced'),
                                 ])
    lectures_count = models.PositiveIntegerField(default=0)
    access_duration = models.CharField(max_length=50, default="Lifetime Access")
    
    class Meta:
        ordering = ['-updated_date']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('course_detail', kwargs={'slug': self.slug})
    
    def get_learning_objectives_list(self):
        return [obj.strip() for obj in self.learning_objectives.split('\n') if obj.strip()]
    
    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Message from {self.name} - {self.created_at.strftime('%Y-%m-%d')}"
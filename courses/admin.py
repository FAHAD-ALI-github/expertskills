from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Course, ContactMessage

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'name', 'email', 'age', 'institution', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'name', 'email', 'institution')
    ordering = ('username',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('name', 'age', 'institution')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('name', 'email', 'age', 'institution')}),
    )

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration', 'skill_level', 'rating', 'is_free', 'updated_date')
    list_filter = ('skill_level', 'is_free', 'updated_date')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('updated_date',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'short_description', 'picture')
        }),
        ('Course Details', {
            'fields': ('duration', 'youtube_link', 'skill_level', 'lectures_count', 'access_duration')
        }),
        ('Learning Content', {
            'fields': ('learning_objectives',),
            'description': 'Enter learning objectives, one per line'
        }),
        ('Pricing & Rating', {
            'fields': ('is_free', 'price', 'rating', 'total_ratings')
        }),
        ('Enrollment', {
            'fields': ('enrolled_students',)
        }),
    )
    
    filter_horizontal = ('enrolled_students',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    
    actions = ['mark_as_read', 'mark_as_unread']
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"
    
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
    mark_as_unread.short_description = "Mark selected messages as unread"
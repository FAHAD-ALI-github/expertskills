from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, ContactMessage

class CustomUserCreationForm(UserCreationForm):
    name = forms.CharField(max_length=100, required=True, 
                          widget=forms.TextInput(attrs={'placeholder': 'Full Name'}))
    email = forms.EmailField(required=True,
                           widget=forms.EmailInput(attrs={'placeholder': 'Email Address'}))
    age = forms.IntegerField(required=False, min_value=13, max_value=100,
                           widget=forms.NumberInput(attrs={'placeholder': 'Age (optional)'}))
    institution = forms.CharField(max_length=200, required=False,
                                widget=forms.TextInput(attrs={'placeholder': 'School/College/University (optional)'}))
    
    class Meta:
        model = User
        fields = ('username', 'name', 'email', 'age', 'institution', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Username'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Confirm Password'})

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your Email'}),
            'message': forms.Textarea(attrs={'placeholder': 'Enter your message', 'rows': 4}),
        }
from django import forms
from Portfolio.models import *

# forms.py

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message', 'rows': 4}),
        }


class ResumeForm(forms.ModelForm):
    class Meta:
        model = ResumeModel
        fields = [
            'title', 'description', 'file', 'profile_pic', 
            'name', 'email', 'phone_number', 
            'address', 'linkedin_url', 'github_url', 
            'portfolio_url', 'education', 'experience', 'skills'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Resume Title', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'placeholder': 'Brief Description', 'class': 'form-control', 'rows': 3}),
            
            'profile_pic': forms.ClearableFileInput(attrs={'multiple': False, 'class': 'form-control'}),
            'file': forms.ClearableFileInput(attrs={'multiple': False, 'class': 'form-control'}),
            
            'name': forms.TextInput(attrs={'placeholder': 'Your Name', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your Email', 'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'placeholder': 'Your Phone Number', 'class': 'form-control'}),
            'address': forms.Textarea(attrs={'placeholder': 'Your Address', 'class': 'form-control', 'rows': 2}),
            
            'linkedin_url': forms.URLInput(attrs={'placeholder': 'LinkedIn URL', 'class': 'form-control'}),
            'github_url': forms.URLInput(attrs={'placeholder': 'GitHub URL', 'class': 'form-control'}),
            'portfolio_url': forms.URLInput(attrs={'placeholder': 'Portfolio URL', 'class': 'form-control'}),
            
            'education': forms.Textarea(attrs={'placeholder': 'Your Education', 'class': 'form-control', 'rows': 4}),
            'experience': forms.Textarea(attrs={'placeholder': 'Your Experience', 'class': 'form-control', 'rows': 4}),
            'skills': forms.Textarea(attrs={'placeholder': 'Your Skills', 'class': 'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make all fields optional (if you want some required, remove them from this loop)
        for field in self.fields.values():
            field.required = False
            
class UserProfileForm(forms.ModelForm):
    
    class Meta:
        model = UserProfileModel
        fields = ['phone', 'gender', 'address', 'profile_image']
        widgets = {
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Address'}),
            'profile_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class UserUpdateForm(forms.ModelForm):
    """To update fields from Custom_user model"""
    class Meta:
        model = Custom_user
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
        }

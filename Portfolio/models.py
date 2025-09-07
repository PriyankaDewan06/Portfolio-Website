from django.db import models

from django.contrib.auth.models import AbstractUser
from django.conf import settings


class Custom_user(AbstractUser):
    
    USER=[
        ('admin','Admin'),
        ('viewer','Viewer')
    ]
    
    user_type=models.CharField(choices=USER,max_length=100,null=True)
    
    def __str__(self):  
        
        return f"{self.user_type}-{self.username}"
    
class UserProfileModel(models.Model):
    GENDER_TYPES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='profile'
    )
    phone = models.CharField(max_length=20, blank=True, null=True)
    gender = models.CharField(choices=GENDER_TYPES, max_length=10, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    
class ResumeModel(models.Model):
    title = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to='resumes/', blank=True, null=True)
    
    # Additional fields
    profile_pic=models.ImageField(upload_to="Media/Pro_pic",null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    portfolio_url = models.URLField(blank=True, null=True)
    education = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    skills = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title or 'Untitled'    

class Contact(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)  # timestamp

    def __str__(self):
        return f"{self.name} - {self.subject}"
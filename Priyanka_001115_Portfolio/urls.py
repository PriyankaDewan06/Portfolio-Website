
from django.contrib import admin
from django.urls import path
from Portfolio.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('home',homePage,name='home'),
    path('', login_view,name="login"),
    path('register/', register_view,name="register_view"),
    path('dashboard/',dashboard, name='dashboard'),
    path("profile/update/", profile_update_view, name="profile_update") ,    
    path('logout_view/',logout_view, name='logout_view'),
    path('addResumeField/', addResumeField,name="addResumeField"),
    path('viewResumeList/', viewResumeList,name="viewResumeList"),
    path('resume_delete/<str:id>', resume_delete,name="resume_delete"),
    path('resume_detail/<str:id>', resume_detail,name="resume_detail"),
    path('resume_edit/<str:id>', resume_edit,name="resume_edit"),
    path("contact/", contact_view, name="contact"),
    path("profile/update/", profile_update_view, name="profile_update"),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

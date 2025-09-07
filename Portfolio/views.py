from django.shortcuts import render,redirect
from Portfolio.models import *

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from Priyanka_001115_Portfolio.forms import *

def login_view(request):
    
    if request.method=='POST':
        username=request.POST.get("username")
        password=request.POST.get("password")
        
        user=authenticate(username=username,password=password)
    
        if user:
            login(request,user)
            return redirect("dashboard")
    
    return render(request,"login.html")


def logout_view(request):
    
    logout(request)
    
    return redirect("login")

def register_view(request):
    
    if request.method=='POST':
        
        username=request.POST.get("username")
        email=request.POST.get("email")
        user_type=request.POST.get("role")
        password=request.POST.get("password")
        confirm_password=request.POST.get("confirm_password")
        
        if password==confirm_password:
            user=Custom_user.objects.create_user(
                username=username,
                email=email,
                user_type=user_type,
                password=password,
            )
            return redirect("login")
       
    return render(request,"register.html")

# Home view
def homePage(request):
   
    return render(request,"home.html")

# dashboard view
@login_required
def dashboard(request):
    if not request.user.is_authenticated:
   

     return redirect('login')
   
    return render(request, 'dashboard.html') 

@login_required
def addResumeField(request):
    
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('viewResumeList') 
    else:
        form = ResumeForm()
        
    
    context={
            'form':form
        }
        
    return render(request,"addResumeField.html",context)

@login_required
def viewResumeList(request):
    
    resume=ResumeModel.objects.all()
    
    context={
        'resumes':resume
    }
    
    return render(request,"viewResumeList.html",context)

@login_required
def resume_detail(request,id):
    resume=ResumeModel.objects.get(id=id)
    
    
    return render(request,"resume_detail.html",{'resume':resume})


@login_required
def resume_edit(request, id):
    
    resume = get_object_or_404(ResumeModel, id=id)
    
    if request.method == 'POST':
        
        form = ResumeForm(request.POST, request.FILES, instance=resume)
        
        if form.is_valid():
            
            form.save()
            
            return redirect('resume_detail', id=resume.id) 
    else:
        form = ResumeForm(instance=resume)
    
    return render(request, 'resume_edit.html', {'form': form, 'resume': resume})

@login_required
def resume_delete(request,id):
    
    resume=ResumeModel.objects.get(id=id).delete()
    
    return redirect("viewResumeList")


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # saves to Contact model
            messages.success(request, " Your message has been sent successfully!")
            return redirect('contact')  # redirect to the same page or another page
        else:
            messages.error(request, " Please correct the errors below.")
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})

@login_required
def profile_update_view(request):
    user = request.user
    profile, created = UserProfileModel.objects.get_or_create(user=user)

    if request.method == "POST":
        user_form = UserUpdateForm(request.POST, instance=user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profile_update")
        else:
            messages.error(request, " Please fix the errors below.")
    else:
        user_form = UserUpdateForm(instance=user)
        profile_form = UserProfileForm(instance=profile)

    return render(request, "profile_update.html", {
        "user_form": user_form,
        "profile_form": profile_form,
    })
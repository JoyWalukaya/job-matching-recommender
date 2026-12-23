from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from .models import Profile
from django.contrib import messages
from django.views.decorators.clickjacking import xframe_options_sameorigin

# showing and saving the logged in student profile
@login_required
def profile(request):
    # fetching this user's profile, creating it the first time they visit
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        # request.FILES carries the uploaded CV, instance edits the existing profile
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            #adding a one time confirmation note
            messages.success(request, "Profile saved.")
            return redirect("profile")
    else:
        # showing the current profile on a normal visit
        form = ProfileForm(instance=profile)
    # returning the page, at the function level so GET and an invalid POST both reach it
    return render(request, "accounts/profile.html", {"form": form})

#serving just the profile form for the slide over drawer
@login_required
@xframe_options_sameorigin
def profile_panel(request):
     profile, created = Profile.objects.get_or_create(user=request.user)
     saved=False
     if request.method == "POST":
          form = ProfileForm(request.POST, request.FILES, instance=profile)
          if form.is_valid():
               form.save()
               saved =True
               form = ProfileForm(instance=profile)  
     else:
        form = ProfileForm(instance=profile)  
     return render(request, "accounts/profile_panel.html", {"form": form, "saved": saved})    
#handling student signup
def signup(request):
    #checking whether the form was submitted
    if request.method =="POST":
        #filling the form with whatever was typed
        form = SignupForm(request.POST)
        #validating it
        if form.is_valid():
            #saving the new user
            user = form.save()
            #logging them in right away
            login(request,user)
            #sending them to the homepage
            return redirect("listing_list")
    else:
            #showing a blank form on a normal visit
            form =SignupForm()
    return render(request,"accounts/signup.html",{"form":form})
         
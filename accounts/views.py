from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from .models import Profile

#showing and saving the logged in student profile
@login_required
def profile(request):
     #fetching this users profile creating it the first time they visit
     profile, created = Profile.objects.get_or_create(user=request.user)
     if request.method =="POST":
          #request.FILES carries the uploaded CV , instance edits the existing profile
          form = ProfileForm(request.POST, request.FILES, instance = profile)
          if form.is_valid():
               form.save()
               return redirect("profile")
          else:
               form= ProfileForm(instance=profile)
          return render(request, "accounts/profile.html", {"form": form})
          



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
         
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignupForm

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
         
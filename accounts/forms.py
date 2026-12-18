from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile

#building a signup form that uses email as the login name
class SignupForm(UserCreationForm):
    #adding ann email field ,required
    email= forms.EmailField(required=True)

    class Meta:
        model=User
        #asking only for the email here the password fields come from user creation form
        fields = ("email",)
        #rejecting an email that is already taken
        def clean_email(self):
            email = self.cleaned_data["email"]
            if User.objects.filter(username= email).exists():
                raise forms.ValidationError("An account with this email already exists.")
            return email

        #saving the user with the email stored as both username and email
        def save(self, commit=True):
            user = super().save(commit=False)
            user.username= self.cleaned_data["email"]
            user.email = self.cleaned_data["email"]
            if commit:
                user.save()
            return user    
#building the form students use to edit their profile
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields=("headline","skills","cv")       
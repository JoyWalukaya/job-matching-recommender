from django.db import models
from django.contrib.auth.models import User

#storing extra details for each student, linked to their account
class Profile(models.Model):
    #tying exactly one profile to one user
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    #storing a short headline like computer science student
    headline = models.CharField(max_length=200, blank=True)
    #storing the skills and background text the matcher will read
    skills = models.TextField(blank=True)
    #storing an optional uploaded CV file
    cv = models.FileField(upload_to="cvs/", blank=True, null=True)

    def __str__(self):
        return f"Profile of {self.user.email}"
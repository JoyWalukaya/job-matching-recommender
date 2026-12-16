from django.db import models

#defining one table that holds jobs, attachments and internships together

class Listing(models.Model):
    #listing the 3 types as fixed choices so the type is always one of these
    LISTING_TYPES = [
        ("job","Job"),
        ("attachment","Attachment"),
        ("internship","Internship"),
    ]

    #storing the short text fields
    title = models.CharField(max_length=200)
    organization= models.CharField(max_length=200)
    location = models.CharField(max_length=120)
    #storing which of the 3 types this listing is shown as a dropdown
    listing_type = models.CharField(max_length=20, choices=LISTING_TYPES)

    #Storing the long description the matcher will read
    description = models.TextField()

    #storing optional extras, blank means the admin can leave them empty
    duration = models.CharField(max_length=80, blank=True)
    deadline= models.DateField(null=True, blank=True)

    #storing the link a student clicks to apply
    apply_url = models.URLField()

    #marking whether an admin has verified the listing
    verified = models.BooleanField(default=False)
    #recording when the listing was added, filled in automatically
    created_at = models.DateTimeField(auto_now_add=True)

#controlling how one listing shows its name in the admin

    def __str__(self):
     return f"{self.title} ({self.get_listing_type_display()})"


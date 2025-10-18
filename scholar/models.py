# api/models.py
# from django.db import models

# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     roll_no = models.IntegerField(unique=True)
#     department = models.CharField(max_length=50)

#     def __str__(self):
#         return self.name
#         return self.roll_no
#         return self.department


# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class NSP(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('finished', 'Finished'),
    ]
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="nsp_records")
    verified_by_institute = models.BooleanField(default=False)
    verified_by_officer = models.BooleanField(default=False)
    found_duplicate = models.BooleanField(default=False)
    selected_for_merit = models.BooleanField(default=False)
    processed_to_pfms = models.BooleanField(default=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def update_status(self):
        if (
            self.verified_by_institute and
            self.verified_by_officer and
            not self.found_duplicate and
            self.selected_for_merit and
            self.processed_to_pfms
        ):
            self.status = 'finished'
        else:
            self.status = 'pending'
        self.save()

    def pending_stage(self):
        if not self.verified_by_institute:
            return "Pending at institute verification"
        elif not self.verified_by_officer:
            return "Pending at officer verification"
        elif self.found_duplicate:
            return "Duplicate found"
        elif not self.selected_for_merit:
            return "Pending merit selection"
        elif not self.processed_to_pfms:
            return "Pending PFMS processing"
        else:
            return "Finished"

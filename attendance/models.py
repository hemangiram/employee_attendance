from django.db import models
from django.contrib.auth.models import User
from datetime import datetime, timedelta


class EmployeeProfile(models.Model):
    ROLE_CHOICE =(
        ("ADMIN","Admin"),
        ("MANAGER","Manager"),
        ("EMPLOYEE","Employee")
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10,choices=ROLE_CHOICE)
    photo = models.ImageField(upload_to="images", null=True, blank=True)


    def __str__(self):
        return self.user.username
    

class Attendance(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    punch_in = models.DateTimeField(auto_now_add=True)
    punch_out = models.DateTimeField(null=True, blank=True)



    def total_hours(self):
        if self.punch_out:
            return(self.punch_out - self.punch_in).seconds // 3600
        return 0
    



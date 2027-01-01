from django.db import models

class Profile(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    role = models.CharField(max_length=50, choices=[('employee', 'Employee'), ('support_staff', 'Support Staff')], default='employee')

    def __str__(self):
        return self.user.username

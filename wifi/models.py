from django.db import models

class WifiUser(models.Model):
    line_user_id = models.CharField(max_length=255, unique=True)
    first_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name

class WifiAccessLog(models.Model):
    user = models.ForeignKey(WifiUser, on_delete=models.CASCADE)
    access_time = models.DateTimeField(auto_now_add=True)
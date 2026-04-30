from django.db import models

class WifiUser(models.Model):
    line_user_id = models.CharField(max_length=255, unique=True)
    first_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name

class WifiAccessLog(models.Model):
    wifi_user = models.ForeignKey(
        WifiUser,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    line_user_id = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    action = models.CharField(max_length=50, default="visit")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.line_user_id} - {self.action}"
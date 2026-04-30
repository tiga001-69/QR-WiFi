from django.contrib import admin
from .models import WifiUser, WifiAccessLog

@admin.register(WifiUser)
class WifiUserAdmin(admin.ModelAdmin):
    list_display = ("line_user_id", "first_name", "phone")
    search_fields = ("line_user_id", "first_name", "phone")

@admin.register(WifiAccessLog)
class WifiAccessLogAdmin(admin.ModelAdmin):
    list_display = ("line_user_id", "wifi_user", "ip_address", "action", "created_at")
    search_fields = ("line_user_id", "ip_address", "action")
    list_filter = ("action", "created_at")
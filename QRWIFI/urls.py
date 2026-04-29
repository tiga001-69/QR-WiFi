from django.contrib import admin
from django.urls import path
from wifi.views import register_page, welcome_page # ลบ index ออกถ้ายังไม่มีฟังก์ชันนี้

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register_page, name='register_page'),
    path('welcome/', welcome_page, name='welcome_page'),
]
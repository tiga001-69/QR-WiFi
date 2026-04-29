from django.shortcuts import render, redirect
from .models import WifiUser, WifiAccessLog

def register_page(request):
    # รับค่า lineUserId
    line_user_id = request.GET.get("lineUserId") or request.POST.get("line_user_id")

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        phone = request.POST.get("phone")

        if not line_user_id or not first_name or not phone:
            return render(request, "wifi/register.html", {
                "line_user_id": line_user_id,
                "error": "กรุณากรอกข้อมูลให้ครบ"
            })

        # บันทึกข้อมูล (เช็ควงเล็บให้ครบเหมือนด้านล่างนี้)
        user, created = WifiUser.objects.get_or_create(
            line_user_id=line_user_id,
            defaults={"first_name": first_name, "phone": phone}
        )
        return redirect("welcome_page")

    return render(request, "wifi/register.html", {"line_user_id": line_user_id})

def welcome_page(request):
    return render(request, "wifi/welcome.html")
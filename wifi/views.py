from django.shortcuts import render,redirect
from .model import WifUser, WifiAccessLog
from .forms import WifiUserForm

def register_page(request):
    # รับค่า lineUserId จากทั้ง GET และ POST
    line_user_id = request.GET.get("lineUserId") or request.POST.get("line_user_id")

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        phone = request.POST.get("phone")

        if not line_user_id or not first_name or not phone:
            return render(request, "wifi/register.html", {
                "line_user_id": line_user_id,
                "error": "กรุณากรอกข้อมูลให้ครบ"
            })

        # บันทึกข้อมูลเข้า Database (WifiUser คือ Model ที่เราสร้างไว้)
        from .models import WifiUser
        user, created = WifiUser.objects.get_or_create(
            line_user_id=line_user_id,
            defaults={
                "first_name": first_name,
                "phone": phone,
            }
        )
        return redirect("welcome_page")

    return render(request, "wifi/register.html", {
        "line_user_id": line_user_id
    })
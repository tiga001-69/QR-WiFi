from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import WifiUser, WifiAccessLog

def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0]
    return request.META.get("REMOTE_ADDR")

def create_access_log(request, line_user_id, action, user=None):
    WifiAccessLog.objects.create(
        wifi_user=user,
        line_user_id=line_user_id or "unknown",
        ip_address=get_client_ip(request),
        user_agent=request.META.get("HTTP_USER_AGENT", ""),
        action=action
    )

def landing_page(request):
    create_access_log(request, "unknown", "visit_landing")
    return render(request, "wifi/landing.html")

def check_user(request):
    line_user_id = request.GET.get("lineUserId")
    if not line_user_id:
        create_access_log(request, "unknown", "missing_line_user_id")
        return JsonResponse({"success": False, "message": "Missing lineUserId"})

    user = WifiUser.objects.filter(line_user_id=line_user_id).first()
    create_access_log(request, line_user_id, "check_user", user)

    if user:
        return JsonResponse({"success": True, "is_registered": True, "redirect_url": "/welcome/"})
    return JsonResponse({"success": True, "is_registered": False, "redirect_url": f"/register/?lineUserId={line_user_id}"})

def register_page(request):
    line_user_id = request.GET.get("lineUserId") or request.POST.get("line_user_id")
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        phone = request.POST.get("phone")
        if not line_user_id or not first_name or not phone:
            create_access_log(request, line_user_id or "unknown", "register_failed")
            return render(request, "wifi/register.html", {"line_user_id": line_user_id, "error": "กรุณากรอกข้อมูลให้ครบ"})

        user, created = WifiUser.objects.get_or_create(
            line_user_id=line_user_id,
            defaults={"first_name": first_name, "phone": phone}
        )
        create_access_log(request, line_user_id, "register_success" if created else "register_existing", user)
        return redirect("welcomeback_page")

    create_access_log(request, line_user_id or "unknown", "view_register")
    return render(request, "wifi/register.html", {"line_user_id": line_user_id})

def welcomeback_page(request):
    create_access_log(request, "unknown", "view_welcomeback")
    return render(request, "wifi/welcomeback.html")
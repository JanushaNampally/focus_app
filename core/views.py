from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout as auth_logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Course, Channel, UserProfile


# Home page
def home(request):
    return render(request, 'home.html')


# ---------------- AUTH ---------------- #

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")
    return render(request, "login.html")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return render(request, "register.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect("onboarding")
    return render(request, "register.html")


def logout_view(request):
    auth_logout(request)
    return redirect("login")


# ---------------- MAIN APP ---------------- #

@login_required
def dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    channels = Channel.objects.all()
    return render(request, 'dashboard.html', {"profile": profile, "channels": channels})


@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {"courses": courses})


@login_required
def channel_list(request):
    channels = Channel.objects.all()
    return render(request, 'channel_list.html', {"channels": channels})


@login_required
def onboarding(request):
    courses = Course.objects.all()
    profile, _ = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        course_id = request.POST.get("course_id")
        reason = request.POST.get("why_reason")
        profile.selected_course_id = course_id
        profile.why_reason = reason
        profile.save()
        return redirect("dashboard")

    return render(request, "onboarding.html", {"courses": courses, "profile": profile})


@login_required
def focus(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    context = {
        "course": profile.selected_course,
        "reason": profile.why_reason,
        "streak": profile.streak,
    }
    return render(request, "focus.html", context)

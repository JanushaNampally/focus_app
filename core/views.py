from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
import json
from .models import SessionLog, Streak, MotivationalQuote
from .utils.youtube import search_educational_videos


# Home Page
def home(request):
    return render(request, "home.html")


# Register
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        # Authenticate before login
        authenticated_user = authenticate(request, username=username, password=password)
        if authenticated_user is not None:
            login(request, authenticated_user)
            messages.success(request, f'Welcome, {username}!')
            return redirect('onboarding')
        else:
            messages.error(request, 'Account created, but login failed.')
            return redirect('login')

    return render(request, "register.html")


# Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')

    return render(request, "login.html")


# Logout
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# Dashboard
@login_required
def dashboard(request):
    user = request.user
    profile = getattr(user, 'profile', None)
    course = getattr(profile, 'course', '') if profile else ''
    videos, quote = [], None

    if course:
        try:
            videos = search_educational_videos(course, max_results=6)
        except Exception:
            videos = []

    quote = MotivationalQuote.objects.order_by('?').first()

    context = {
        'course': course,
        'videos': videos,
        'quote': quote,
        'streak': getattr(user, 'streak', None),
    }
    return render(request, "core/dashboard.html", context)


# Course List
@login_required
def course_list(request):
    courses = [
        {"name": "Python Basics", "id": 1},
        {"name": "Data Science", "id": 2},
        {"name": "Machine Learning", "id": 3},
    ]
    return render(request, "course_list.html", {"courses": courses})


# Channels
@login_required
def channel_list(request):
    channels = [
        {"name": "Corey Schafer", "link": "https://youtube.com/coreyms"},
        {"name": "FreeCodeCamp", "link": "https://youtube.com/freecodecamp"},
        {"name": "Tech With Tim", "link": "https://youtube.com/techwithtim"},
    ]
    return render(request, "channel_list.html", {"channels": channels})


# Focus Page
@login_required
def focus(request):
    course_id = request.GET.get("id", "1")
    course_map = {
        "1": "Python Basics",
        "2": "Data Science",
        "3": "Machine Learning",
    }
    course_name = course_map.get(course_id, "Unknown")
    return render(request, "focus.html", {"course_name": course_name})


# Onboarding
@login_required
def onboarding(request):
    if request.method == "POST":
        goal = request.POST.get("goal")
        motivation = request.POST.get("motivation")
        request.session["goal"] = goal
        request.session["motivation"] = motivation
        return redirect("dashboard")

    return render(request, "onboarding.html")


# Session API
@require_POST
@login_required
def session_start(request):
    sl = SessionLog.objects.create(user=request.user, focus_mode=True)
    return JsonResponse({'ok': True, 'session_id': sl.id})


@require_POST
@login_required
def session_end(request):
    sl = SessionLog.objects.filter(user=request.user, end_time__isnull=True).order_by('-start_time').first()
    if sl:
        sl.end_time = timezone.now()
        sl.save()
    return JsonResponse({'ok': True})


@require_POST
@login_required
def session_complete(request):
    try:
        body = json.loads(request.body or '{}')
        completed = body.get('completed', True)
    except:
        completed = True
    sl = SessionLog.objects.filter(user=request.user, end_time__isnull=True).order_by('-start_time').first()
    if sl:
        sl.end_time = timezone.now()
        sl.completed = completed
        sl.save()

    streak = getattr(request.user, 'streak', None)
    if completed and streak:
        streak.increment(date=timezone.now().date())
    elif not completed and streak:
        streak.reset()

    return JsonResponse({'ok': True})

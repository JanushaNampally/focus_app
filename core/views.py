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
from django.shortcuts import render

def home(request):
    return render(request, ' templates/home.html')

# The YouTube utility is optional at import time (avoid import-time errors)
try:
    from .utils.youtube import search_educational_videos
except Exception:
    # If that module is missing or broken, fall back to a safe stub.
    def search_educational_videos(query, max_results=6):
        return []

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')  # or wherever you want
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')

def toggle_theme(request):
    current = request.session.get('theme', 'light')
    request.session['theme'] = 'dark' if current == 'light' else 'light'
    return redirect(request.META.get('HTTP_REFERER', '/'))

def home(request):
    return render(request, "home.html")

# -------------------------
# Auth: register / login / logout
# -------------------------
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Basic validation
        if not username or not password1:
            messages.error(request, "Please provide a username and password.")
            return redirect('register')

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        # authenticate & login
        user_auth = authenticate(request, username=username, password=password1)
        if user_auth:
            login(request, user_auth)
            messages.success(request, f"Welcome, {username}!")
            return redirect('onboarding')
        else:
            messages.success(request, "Account created. Please log in.")
            return redirect('login')

    return render(request, "register.html")
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'login.html')   # ✅ Fixed here
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

# -------------------------
# Dashboard and content
# -------------------------
@login_required
def dashboard(request):
    user = request.user
    profile = getattr(user, 'profile', None)
    course = getattr(profile, 'course', '') if profile else ''
    videos = []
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


@login_required
def course_list(request):
    # Static list for now; you can replace with DB-backed courses later
    courses = [
        {"name": "Python Basics", "id": 1},
        {"name": "Data Science", "id": 2},
        {"name": "Machine Learning", "id": 3},
    ]
    return render(request, "course_list.html", {"courses": courses})


@login_required
def channel_list(request):
    channels = [
        {"name": "Corey Schafer", "link": "https://youtube.com/coreyms"},
        {"name": "FreeCodeCamp", "link": "https://youtube.com/freecodecamp"},
        {"name": "Tech With Tim", "link": "https://youtube.com/techwithtim"},
    ]
    return render(request, "channel_list.html", {"channels": channels})


@login_required
def focus(request):
    course_id = request.GET.get("id", "1")
    course_map = {"1": "Python Basics", "2": "Data Science", "3": "Machine Learning"}
    course_name = course_map.get(course_id, "Unknown")
    return render(request, "focus.html", {"course_name": course_name})


@login_required
def onboarding(request):
    if request.method == "POST":
        goal = request.POST.get("goal")
        motivation = request.POST.get("motivation")
        request.session["goal"] = goal
        request.session["motivation"] = motivation
        return redirect("dashboard")
    return render(request, "onboarding.html")


# -------------------------
# Session API endpoints
# -------------------------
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
    except Exception:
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

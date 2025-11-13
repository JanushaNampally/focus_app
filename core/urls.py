from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('onboarding/', views.onboarding, name='onboarding'),
    path('courses/', views.course_list, name='course_list'),
    path('channels/', views.channel_list, name='channel_list'),
    path('focus/', views.focus, name='focus'),

    # API/session endpoints (these are POST only)
    path('session/start/', views.session_start, name='session_start'),
    path('session/end/', views.session_end, name='session_end'),
    path('session/complete/', views.session_complete, name='session_complete'),
]

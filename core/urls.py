'''from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name="home"),

    # Auth
    path('login/', views.login_view, name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),  

    # Dashboard + onboarding
    path('dashboard/', views.dashboard, name="dashboard"),
    path('onboarding/', views.onboarding, name="onboarding"),
    path('focus/', views.focus, name="focus"),

    path('courses/', views.course_list, name="course_list"),   
    path('channels/', views.channel_list, name="channel_list"),
    # Google login (social-auth)
    path('auth/', include('social_django.urls', namespace='social')),
]
'''
# core/urls.py
from django.urls import path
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

    # API/session endpoints
    path('session/start/', views.session_start, name='session_start'),
    path('session/end/', views.session_end, name='session_end'),
    path('session/complete/', views.session_complete, name='session_complete'),
]

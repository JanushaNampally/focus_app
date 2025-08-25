from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name="home"),

    # Auth
    path('login/', views.login_view, name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),   # ✅ fixed

    # Dashboard + onboarding
    path('dashboard/', views.dashboard, name="dashboard"),
    path('onboarding/', views.onboarding, name="onboarding"),
    path('focus/', views.focus, name="focus"),

    path('courses/', views.course_list, name="course_list"),   # ✅ add this
    path('channels/', views.channel_list, name="channel_list"),
    # Google login (social-auth)
    path('auth/', include('social_django.urls', namespace='social')),
]

'''from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('auth/', include('social_django.urls', namespace='social')),  # ✅ move here
]
'''
'''
from django.urls import path, include
from . import views   # ✅ this was missing

urlpatterns = [
    path('', views.home, name='home'),
    path('', include('core.urls', namespace='core')),

    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('courses/', views.course_list, name='course_list'),
    path('channels/', views.channel_list, name='channel_list'),
    path('focus/', views.focus, name='focus'),
    path('onboarding/', views.onboarding, name='onboarding'),
]

'''
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    # ✅ include core app URLs
]

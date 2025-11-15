from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),

    # LOGIN
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(template_name='login.html'),
        name='login'
    ),

    # LOGOUT
    path(
        'logout/',
        LogoutView.as_view(next_page='/accounts/login/'),
        name='logout'
    ),

    # APP
    path('', include('netflix.urls')),
]

from django.urls import path
from .views import signup_view, login_view, get_platforms

urlpatterns = [
    path("signup/", signup_view),
    path("login/", login_view),
    path("platforms/", get_platforms),
]
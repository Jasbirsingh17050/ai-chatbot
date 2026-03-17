from django.urls import path
from .views import SignupView, Loginview

urlpatterns = [
    path("signup/", SignupView.as_view()),
    path("login/", Loginview.as_view()),
]
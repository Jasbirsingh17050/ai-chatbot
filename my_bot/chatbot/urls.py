from django.urls import path
from .views import ChatbotView , ChatHistoryView

urlpatterns = [

path("chat/", ChatbotView.as_view()),
path("history/", ChatHistoryView.as_view()),

]
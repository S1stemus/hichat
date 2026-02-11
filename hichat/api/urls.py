from django.urls import path
from api.views.chat import  ChatCreateView, ChatMessageView, ChatRetrieveDeleteView

urlpatterns = [
    path('chat/', ChatCreateView.as_view()),
    path('chat/<int:chat_id>/', ChatRetrieveDeleteView.as_view()),
    path('chat/<int:chat_id>/message/', ChatMessageView.as_view()),
]

from django.urls import path

from apps.chat.views.chat_view import (
    create_conversation,
    send_chat_message,
)
from apps.chat.views.page_view import home


urlpatterns = [
    # Frontend
    path("", home, name="home"),

    # Chat APIs
    path(
        "conversations/",
        create_conversation,
        name="create_conversation",
    ),
    path(
        "messages/",
        send_chat_message,
        name="send_chat_message",
    ),
]

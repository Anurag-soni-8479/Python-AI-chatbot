from django.contrib import admin
from django.urls import path, include
from apps.chat.views.page_view import home

urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
    path("api/chat/", include("apps.chat.urls")),
]
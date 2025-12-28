from django.urls import path
from .views import MessageCreateApiView

urlpatterns = [
    path('message/', MessageCreateApiView.as_view(), name="message-list-create")
]

from django.urls import path, include
from . import views

app_name = "api"
urlpatterns = [
    path("check-url", views.checkUrl, name="check_url"),
    # path("ai/generate", views.aiGenerate, name="ai_generate")
]

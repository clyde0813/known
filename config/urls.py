from django.urls import path, include

handler404 = "hosting.views.handler404"

urlpatterns = [
    path("", include("hosting.urls"))
]

from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="toy_index"),
    path("/<str:path>", views.detail, name="toy_detail"),
]

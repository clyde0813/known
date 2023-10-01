from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="hosting_index"),
    path("ads.txt", views.ads_txt),
    path("<str:path>", views.detail, name="hosting_detail"),
    path("@/options", views.options, name="hosting_options"),
    path("@/info", views.info, name="hosting_info"),
    path("@/list", views.hosting_list, name="hosting_list"),
    path("@/precautions", views.precautions, name="hosting_precautions"),
    path("@/create", views.create, name="hosting_create"),
    path("@/check-url", views.checkUrl, name="hosting_check-url"),
]

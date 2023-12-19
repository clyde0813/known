from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="hosting_index"),
    path("ads.txt", views.ads_txt),
    path("robots.txt", views.robots_txt),
    path("sitemap.xml", views.sitemap_xml),
    path("<str:path>", views.detail, name="hosting_detail"),
    path("@/info", views.info, name="hosting_info"),
    path("@/learn", views.learn, name="hosting_learn"),
    path("@/results", views.results, name="hosting_results"),
    path("@/warning", views.warning, name="hosting_warning"),
    path("@/create", views.create, name="hosting_create"),
    # path("@/ai", views.ai_create, name="hosting_ai_create"),
    path("@/patch-notes", views.patchNote, name="hosting_patchNote"),
    path("@/toys/", include("toy.urls")),
    path("@/api/", include("api.urls"))
]

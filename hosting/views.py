import datetime
from django.db.models import Count
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import HTML, Views, UnavailablePath, PatchNote
from toy.models import HTML as Toys_HTML
from func.ip import get_client_ip


# Create your views here.
def index(request):
    updated_date = PatchNote.objects.order_by("created_date").last().created_date
    context = {"updated_date": updated_date}
    return render(request, "hosting/index.html", context)


def results(request):
    sort = request.GET.get("sort", default=None)
    if sort == "alphabet":
        html_objects = HTML.objects.all().order_by("path")
    elif sort == "views":
        html_objects = HTML.objects.all().annotate(views_count=Count("views")).order_by("-views_count")
    elif sort == "latest":
        html_objects = HTML.objects.all().order_by("-created_date")
    elif sort == "date":
        html_objects = HTML.objects.all().order_by("created_date")
    else:
        html_objects = HTML.objects.all().order_by("-created_date")
    context = {"objects": html_objects}
    return render(request, "hosting/results.html", context)


def detail(request, path):
    html = get_object_or_404(HTML, path=path).html
    ip_address = get_client_ip(request)
    if Views.objects.filter(html__path=path).exists() is False:
        Views.objects.create(ip_address=ip_address, html=HTML.objects.get(path=path))
    elif datetime.datetime.now() - Views.objects.filter(html__path=path).last().date >= datetime.timedelta(
            minutes=1):
        Views.objects.create(ip_address=ip_address, html=HTML.objects.get(path=path))
    views = Views.objects.filter(html__path=path).count()
    context = {"path": path, "views": views, "html": html}
    return render(request, "hosting/detail.html", context)


def info(request):
    return render(request, "hosting/info.html")


def learn(request):
    return render(request, "hosting/learn.html")


def warning(request):
    return render(request, "hosting/warning.html")


def create(request):
    if request.method == "POST":
        try:
            if len(request.body) >= 1000000:
                context = {"html_error": "The HTML size is too large. Please upload it under 1MB."}
                return render(request, "hosting/create.html", context)
            ip_address = get_client_ip(request)
            html = request.POST.get("html", default=None)
            description = request.POST.get("description", default=None)
            path = request.POST.get("path", default=None)
            path = str(path).replace(" ", "").replace("/", "")
            is_available = True
            if len(path) >= 1000:
                is_available = False
            if UnavailablePath.objects.filter(path=path).exists():
                is_available = False
            if HTML.objects.filter(path=path).exists():
                is_available = False
            if is_available is False:
                context = {"path_error": "Unavailable URL path"}
                return render(request, "hosting/create.html", context)
            # if datetime.datetime.now() - HTML.objects.filter(
            #         ip_address=get_client_ip(request)).last().date >= datetime.timedelta(
            #         minutes=5):
            #     context = {"html_error": ""}
            #     return render(request, "hosting/create.html", context)
            if is_available:
                HTML.objects.create(ip_address=ip_address, html=html, description=description, path=path)
            return redirect("hosting_detail", path)
        except Exception as e:
            context = {"html_error": "Oops! Something went wrong."}
            return render(request, "hosting/create.html", context)
    return render(request, "hosting/create.html")


def checkUrl(request):
    path = request.GET.get("desiredURL", default=None)
    path = str(path).replace(" ", "").replace("/", "")
    is_available = True
    if len(path) >= 1000:
        is_available = False
    if UnavailablePath.objects.filter(path=path).exists():
        is_available = False
    if HTML.objects.filter(path=path).exists():
        is_available = False
    response_data = {
        "available": is_available,
        "path": str(path)
    }
    return JsonResponse(response_data)


def patchNote(request):
    patch_objects = PatchNote.objects.all().order_by("-created_date")
    context = {"objects": patch_objects}
    return render(request, "hosting/patch-notes.html", context)


def handler404(request, *args, **argv):
    return render(request, "hosting/404.html")


def ads_txt(request):
    text = "google.com, pub-3017845272648516, DIRECT, f08c47fec0942fa0"
    return HttpResponse(text)


def robots_txt(request):
    return render(request, "common/robots.txt", content_type='text/txt')


def sitemap_xml(request):
    url_paths = ["@/info", "@/learn", "@/warning", "@/results", "@/create", "@/toys", "@/patch-notes"]
    results_path = list(HTML.objects.all().values_list("path", flat=True))
    toys_path = []
    for i in list(Toys_HTML.objects.all().values_list("path", flat=True)):
        toys_path.append("@/toys/" + i)
    paths = url_paths + results_path + toys_path
    context = {"paths": paths}
    return render(request, "common/sitemap.xml", context=context, content_type='text/xml')

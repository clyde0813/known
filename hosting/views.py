import datetime
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt

from .models import HTML, Views, UnavailablePath
from func.ip import get_client_ip


# Create your views here.
def index(request):
    return render(request, "hosting/index.html")


def hosting_list(request):
    html_objects = HTML.objects.all()
    context = {"objects": html_objects}
    return render(request, "hosting/lists.html", context)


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


def options(request):
    return render(request, "hosting/options.html")


def info(request):
    return render(request, "hosting/info.html")


def precautions(request):
    return render(request, "hosting/precautions.html")


def create(request):
    if request.method == "POST":
        if len(request.body) >= 1000000:
            context = {"html_error": "The HTML size is too large. Please upload it under 1MB."}
            return render(request, "hosting/create.html", context)
        ip_address = get_client_ip(request)
        html = request.POST.get("html", default=None)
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
        else:
            HTML.objects.create(ip_address=ip_address, html=html, path=path)
        return redirect("hosting_detail", path)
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


def handler404(request, *args, **argv):
    return render(request, "hosting/404.html")


def ads_txt(request):
    text = "google.com, pub-3017845272648516, DIRECT, f08c47fec0942fa0"
    return HttpResponse(text)

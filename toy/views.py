from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from toy.models import HTML


# Create your views here.
def index(request):
    sort = request.GET.get("sort", default=None)
    if sort == "alphabet":
        html_objects = HTML.objects.all().order_by("-name")
    elif sort == "update":
        html_objects = HTML.objects.all().order_by("-id")
    else:
        html_objects = HTML.objects.all().order_by("-name")
    context = {"objects": html_objects}
    return render(request, "toy/index.html", context)


def detail(request, path):
    html = get_object_or_404(HTML, path=path).html
    context = {"html": html}
    return render(request, "toy/detail.html", context)

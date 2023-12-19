from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt

import config.settings.dev
from func.path_func import path_adjust, path_check
from openai import OpenAI


# Create your views here.
def checkUrl(request):
    path = path_adjust(request.GET.get("desiredURL", default=None))
    is_available = path_check(path)
    response_data = {
        "available": is_available,
        "path": path
    }
    return JsonResponse(response_data)


@csrf_exempt
def aiGenerate(request):
    if request.method == "POST":
        context = request.POST.get("data")
        client = OpenAI(api_key=config.settings.dev.get_secret("OPENAI"))
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            temperature=1.0,
            messages=[
                {"role": "system",
                 "content": "You are a html generator. You should make it pretty using bootstrap, and the content shouldn't be poor. If possible, fill the entire page. You can only respond to html. The content of result should be all English. "},
                {"role": "user", "content": context}
            ]
        )

        result = response.choices[0].message.content
        return HttpResponse(result)

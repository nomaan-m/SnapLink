from django.shortcuts import render, redirect
from .models import ShortLink
import random
import string
from django.http import HttpResponse


def index(request):

    context = {}

    if request.method == "POST":

        url = request.POST["long_url"]
        alias = request.POST["alias"]

        if alias != "":
            if ShortLink.objects.filter(short_code=alias).exists():
              context = {"error":"This alias already exists."}
              return render(request, "index.html", context)

        # Generate random alias if user didn't enter one
        if alias == "":

            while True:

                alias = ''.join(
                    random.choices(
                        string.ascii_letters + string.digits,
                        k=6
                    )
                )

                if not ShortLink.objects.filter(short_code=alias).exists():
                    break

        ShortLink.objects.create(
            original_url=url,
            short_code=alias
        )

        context = {
            "original_url":url,
            "short_url":request.build_absolute_uri("/" + alias),
        }

        print("Saved Successfully")

    context["links"] = ShortLink.objects.all().order_by("-id")

    return render(request, "index.html", context)

def redirect_url(request, code):
    link = ShortLink.objects.get(short_code = code)

    return redirect(link.original_url)

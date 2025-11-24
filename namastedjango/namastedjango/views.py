from django.http import HttpResponse


def namaste_django(request):
    return HttpResponse("<h1>Namaste Django!</h1>")

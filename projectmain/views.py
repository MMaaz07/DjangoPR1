from django.http import HttpResponse
def home(request):
    return HttpResponse("<h1>Welcome to 10k Coders</h1>")
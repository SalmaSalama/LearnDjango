"""Views for the api application."""
from django.http import HttpResponse

def home(_request):
    """Return a simple HTTP response."""
    return HttpResponse("Hello gays")

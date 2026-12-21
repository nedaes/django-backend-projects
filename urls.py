from django.contrib import admin
from django.urls import include, path
from django.http import JsonResponse

def index(request):
    return JsonResponse({"projects": {
        "blog": "/blog/posts/",
        "registration": "/accounts/register/",
        "login": "/accounts/login/",
        "books": "/library/books/",
        "admin": "/admin/",
    }})

urlpatterns = [
    path("", index),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("blog/", include("blog.urls")),
    path("library/", include("library.urls")),
]

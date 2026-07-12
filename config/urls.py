from django.contrib import admin
from django.urls import include, path

from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def api_root(request):
    return Response(
        {
            "transactions":
            request.build_absolute_uri("transactions/"),
            "types":
            request.build_absolute_uri("directories/types/"),
            "categories":
            request.build_absolute_uri("directories/categories/"),
            "subcategories":
            request.build_absolute_uri("directories/subcategories/"),
        }
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.transactions.urls")),
    path("directories/", include("apps.directories.urls")),
    path("api/", api_root, name="api-root"),
    path("api/transactions/", include("apps.transactions.api_urls")),
    path("api/directories/", include("apps.directories.api_urls")),
]

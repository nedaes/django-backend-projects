from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer, BookFilters

@api_view(["GET"])
@permission_classes([AllowAny])
def book_list(request):
    filters = BookFilters(data=request.query_params)
    filters.is_valid(raise_exception=True)
    params = filters.validated_data
    books = Book.objects.filter(
        price__gte=params["min_price"],
        price__lte=params["max_price"],
        author__icontains=params["author"],
        name__icontains=params["name"],
    ).order_by("name", "id")
    return Response(BookSerializer(books, many=True).data)

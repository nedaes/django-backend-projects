from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ("id", "name", "author", "price")

class BookFilters(serializers.Serializer):
    min_price = serializers.IntegerField(min_value=0, required=False, default=0)
    max_price = serializers.IntegerField(min_value=0, required=False, default=100000)
    author = serializers.CharField(required=False, allow_blank=True, max_length=50, default="")
    name = serializers.CharField(required=False, allow_blank=True, max_length=50, default="")

    def validate(self, attrs):
        if attrs["min_price"] > attrs["max_price"]:
            raise serializers.ValidationError("min_price must not exceed max_price.")
        return attrs

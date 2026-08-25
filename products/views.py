from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from django.core.cache import cache

class ProductSearchView(APIView):
    def get(self, request):
        query = request.query_params.get("q", "")
        products = Product.objects.filter(title__icontains=query)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    
class ProductAutocompleteView(APIView):

    def get(self, request):

        query = request.query_params.get("q", "").strip().lower()

        cache_key = f"autocomplete:{query}"

        cached_data = cache.get(cache_key)

        if cached_data is not None:
            return Response(cached_data)

        products = Product.objects.filter(
            title__istartswith=query
        )[:10]

        serializer = ProductSerializer(products, many=True)

        data = serializer.data

        cache.set(cache_key, data, timeout=300)

        return Response(data)
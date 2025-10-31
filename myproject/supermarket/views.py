from decimal import Decimal, InvalidOperation
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer


# 1. all products
@api_view(["GET"])
def list_products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# 2. products costing more than 10 euros
@api_view(["GET"])
def products_price_gt_10(request):
    products = Product.objects.filter(price__gt=10)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# 3. products with stock > 50
@api_view(["GET"])
def products_stock_gt_50(request):
    products = Product.objects.filter(stock__gt=50)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# 4. same filters with variable X
@api_view(["GET"])
def products_price_gt(request, value):
    try:
        value = Decimal(value)
    except (InvalidOperation, TypeError):
        return Response({"detail": "Invalid value"}, status=status.HTTP_400_BAD_REQUEST)
    products = Product.objects.filter(price__gt=value)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def products_stock_lt(request, value):
    try:
        value = int(value)
    except (ValueError, TypeError):
        return Response({"detail": "Invalid value"}, status=status.HTTP_400_BAD_REQUEST)
    products = Product.objects.filter(stock__lt=value)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# 5. product by id
@api_view(["GET"])
def product_detail(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"detail": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(product)
    return Response(serializer.data, status=status.HTTP_200_OK)


# 6. add product
@api_view(["POST"])
def add_product(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

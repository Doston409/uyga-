from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.product.models import Product
from api.admin.seralizers.product_seralize import ProductSeralizer



class ProductListApiView(APIView):

    def get(self, request):
        product_obj = Product.objects.all()
        product_data = ProductSeralizer(product_obj, many=True)
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "product": product_data.data
        }
        return Response(data, status=status.HTTP_200_OK)
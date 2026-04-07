from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.product.models import Product
from api.admin.seralizers.kompyuter_seralizer import KompyuterSeralizer



class KompyuterListApiView(APIView):

    def get(self, request):
        kompyuter_obj = Product.objects.all()
        kompyuter_data = KompyuterSeralizer(kompyuter_obj, many=True)
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "product": kompyuter_data.data
        }
        return Response(data, status=status.HTTP_200_OK)
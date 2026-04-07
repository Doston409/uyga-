from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.product.models import Product
from api.admin.seralizers.naushnik_seralizer import NaushnikSeralizer



class KompyuterListApiView(APIView):

    def get(self, request):
        naushnik_obj = Product.objects.all()
        naushnik_data = NaushnikSeralizer(naushnik_obj, many=True)
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "product": naushnik_data.data
        }
        return Response(data, status=status.HTTP_200_OK)
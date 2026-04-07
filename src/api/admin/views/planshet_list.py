from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.product.models import Product
from api.admin.seralizers.planshet_seralizer import PlanshetSeralizer



class PlanshetListApiView(APIView):

    def get(self, request):
        planshet_obj = Product.objects.all()
        planshet_data = PlanshetSeralizer(planshet_obj, many=True)
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "product": planshet_data.data
        }
        return Response(data, status=status.HTTP_200_OK)
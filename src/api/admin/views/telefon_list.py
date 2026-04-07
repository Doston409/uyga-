from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.telefon.models import Telefon
from api.admin.seralizers.telefon_seralizer import TelefonSeralizer



class TelefonListApiView(APIView):

    def get(self, request):
        telefon_obj = Telefon.objects.all()
        telefon_data = TelefonSeralizer(telefon_obj, many=True)
        data = {
            "message": "ok",
            "status": "backenddan salomlar",
            "product": telefon_data.data
        }
        return Response(data, status=status.HTTP_200_OK)
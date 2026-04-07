from rest_framework.serializers import ModelSerializer
from apps.product.models import Telefon


class TelefonSeralizer(ModelSerializer):

    class Meta:

        model = Telefon
        fields = '__all__'

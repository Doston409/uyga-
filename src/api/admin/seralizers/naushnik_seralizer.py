from rest_framework.serializers import ModelSerializer
from apps.product.models import Naushnik


class NaushnikSeralizer(ModelSerializer):

    class Meta:

        model = Naushnik
        fields = '__all__'

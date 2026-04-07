from rest_framework.serializers import ModelSerializer
from apps.product.models import Kompyuter


class KompyuterSeralizer(ModelSerializer):

    class Meta:

        model = Kompyuter
        fields = '__all__'

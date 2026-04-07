from rest_framework.serializers import ModelSerializer
from apps.product.models import Planshet


class PlanshetSeralizer(ModelSerializer):

    class Meta:

        model = Planshet
        fields = '__all__'

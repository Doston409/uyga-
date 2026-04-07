from rest_framework.serializers import ModelSerializer
from apps.product.models import Product


class ProductSeralizer(ModelSerializer):

    class Meta:

        model = Product
        fields = '__all__'

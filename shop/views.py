from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet
from rest_framework.response import Response
 
from shop.models import Category, Product
from shop.serializers import CategorySerializer,ProductSerializer

class CategoryViewset(ReadOnlyModelViewSet):

    serializer_class = CategorySerializer
 
    def get_queryset(self):
        return Category.objects.all()

class ProductViewset(ModelViewSet):

    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.all()

#UTILISATION DE APIView POUR COMPRENDRE LE FONCTIONNEMENT
# class ProductAPIView(APIView):

#     def get(self, *args, **kwargs):
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)
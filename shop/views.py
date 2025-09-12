from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated # Nous importons la permission IsAuthenticated

from shop.models import Article, Category, Product
from shop.permissions import IsAdminAuthenticated
from shop.serializers import ArticleSerializer, CategoryDetailSerializer, CategoryListSerializer,ProductSerializer

class AdminCategoryViewset(ModelViewSet):
 
    serializer_class = CategoryListSerializer   
    # Ajoutons un attribut de classe qui nous permet de définir notre serializer de détail
    detail_serializer_class = CategoryDetailSerializer

# Nous avons simplement à appliquer la permission sur le viewset
    # permission_classes = [IsAuthenticated]
    
# On restreint l’accès aux seules personnes authentifiées et administrateurs
    permission_classes = [IsAdminAuthenticated]
    def get_queryset(self):
        return Category.objects.filter(active=True)
 
    @action(detail=True, methods=['post'])
    def disable(self, request, pk):
        # Nous pouvons maintenant simplement appeler la méthode disable
        self.get_object().disable()
        return Response()
    
    def get_serializer_class(self):
    # Si l'action demandée est retrieve(comporte un id dans l'url) nous retournons le serializer de détail
        if self.action == 'retrieve':
            return self.detail_serializer_class
        return super().get_serializer_class()



class CategoryViewset(ReadOnlyModelViewSet):
 
    serializer_class = CategoryListSerializer   
    # Ajoutons un attribut de classe qui nous permet de définir notre serializer de détail
    detail_serializer_class = CategoryDetailSerializer

    def get_queryset(self):
        return Category.objects.filter(active=False)
    
    def get_serializer_class(self):
    # Si l'action demandée est retrieve(comporte un id dans l'url) nous retournons le serializer de détail
        if self.action == 'retrieve':
            return self.detail_serializer_class
        return super().get_serializer_class()




#Affichage des produits en fonction de la catégorie
class ProductViewset(ReadOnlyModelViewSet):
 
    serializer_class = ProductSerializer
 
    def get_queryset(self):
    # Nous récupérons tous les produits dans une variable nommée queryset
        queryset = Product.objects.filter(active=False)
        # Vérifions la présence du paramètre ‘category_id’ dans l’url et si oui alors appliquons notre filtre
        category_id = self.request.GET.get('category_id')
        if category_id is not None:
            queryset = queryset.filter(category_id=category_id)
        return queryset
    
#Affichage des articles en fonction du produit, quand l'id du produit est passé dans l'url
class ArticleViewset(ReadOnlyModelViewSet):


    serializer_class = ArticleSerializer

    def get_queryset(self):
        queryset = Article.objects.all()
        product_id = self.request.GET.get('product_id')
        if product_id is not None:
            queryset = queryset.filter(product_id=product_id)
        return queryset


#UTILISATION DE ModelViewSet POUR permettre les opérations en lecture et écriture
# class ProductViewset(ModelViewSet):

#     serializer_class = ProductSerializer

#     def get_queryset(self):
#         return Product.objects.all()
    

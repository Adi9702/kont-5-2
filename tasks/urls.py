from django.urls import path
from rest_framework.routers import DefaultRouter
from tasks.views import ProductViewSet, ProductImageViewSet

router = DefaultRouter()
router.register("products", ProductViewSet, basename="products")
# это регистрирует маршруты для ProductViewSet
router.register("product-image", ProductImageViewSet, basename="product_images")
# это регистрирует маршруты для ProductImageViewSet

urlpatterns = [
    
]

urlpatterns += router.urls
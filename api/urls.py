from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers

router = routers.DefaultRouter()

router.register("carts",views.CartViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("products", views.ApiProducts.as_view(), name='products'),
    path("products/<str:pk>",views.ApiProduct.as_view(), name='product'),
    path("categories", views.ApiCategories.as_view(), name='categories'),
    path("categories/<str:pk>", views.ApiCategory.as_view(), name='category'),
]
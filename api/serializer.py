from rest_framework import serializers
from storeapp.models import Product, Category, Cart, CartItems, ProductImage

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["category_id", "title", "slug"]

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "product", "image"]

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    uploaded_images = serializers.ListField(
        child = serializers.ImageField(max_length=1000000, allow_empty_file=False, use_url=False),
        write_only = True
    )
    class Meta:
        model = Product
        fields = ["id", "name", "description", "inventory", "price", "images", "uploaded_images"]

    def create(self, validated_data):
        uploaded_images = validated_data.pop("uploaded_images")
        product = Product.objects.create(**validated_data)
        for image in uploaded_images:
            product_image = ProductImage.objects.create(product=product, image=image)
        return product

class SimpleProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "price"]

class CartItemSerializer(serializers.ModelSerializer):
    product = SimpleProductSerializer(many = False)
    sub_total = serializers.SerializerMethodField(method_name="total")
    class Meta:
        model = CartItems
        fields = ["id", "cart", "product", "quantity", "sub_total"]
    
    def total(self, cartitem:CartItems):
        return cartitem.quantity*cartitem.product.price

class CartSerializer(serializers.ModelSerializer):
    id = serializers.UUIDField(read_only = True)
    items = CartItemSerializer(many=True, read_only=True)
    grand_total = serializers.SerializerMethodField(method_name="main_total")
    class Meta:
        model = Cart
        fields = ["id", "items", "grand_total"]

    def main_total(self, cart:Cart):
        items = cart.items.all()
        total = sum([item.quantity*item.product.price for item in items])
        return total 
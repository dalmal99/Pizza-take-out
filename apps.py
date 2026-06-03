from django.contrib import admin
from .models import Category, Topping, Pizza, Drink, Order, OrderItem, Cart, CartItem, ProductImage, DrinkImage

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Topping)
class ToppingAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'available')
    list_filter = ('available',)
    search_fields = ('name',)
    list_editable = ('price', 'available')


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
    fields = ('image', 'alt_text', 'order')


@admin.register(Pizza)
class PizzaAdmin(admin.ModelAdmin):
    list_display = ('name', 'size', 'base_price', 'category', 'available', 'max_toppings', 'image_thumbnail')
    list_filter = ('size', 'category', 'available')
    search_fields = ('name', 'description')
    list_editable = ('base_price', 'available')
    inlines = [ProductImageInline]
    
    def image_thumbnail(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />'
        return 'No Image'
    image_thumbnail.short_description = 'Image'
    image_thumbnail.allow_tags = True


class DrinkImageInline(admin.TabularInline):
    model = DrinkImage
    extra = 2
    fields = ('image', 'alt_text', 'order')


@admin.register(Drink)
class DrinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'size', 'price', 'category', 'available', 'image_thumbnail')
    list_filter = ('size', 'category', 'available')
    search_fields = ('name',)
    list_editable = ('price', 'available')
    inlines = [DrinkImageInline]
    
    def image_thumbnail(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />'
        return 'No Image'
    image_thumbnail.short_description = 'Image'
    image_thumbnail.allow_tags = True


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('item_type', 'pizza', 'drink', 'quantity', 'price')
    can_delete = False
    
    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'user__email', 'id')
    readonly_fields = ('user', 'created_at', 'updated_at', 'total_price')
    list_editable = ('status',)
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'status', 'total_price')
        }),
        ('Delivery Details', {
            'fields': ('delivery_address', 'special_instructions')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'item_type', 'get_item_name', 'quantity', 'price')
    list_filter = ('item_type',)
    readonly_fields = ('order', 'item_type', 'pizza', 'drink', 'quantity', 'price')
    
    def get_item_name(self, obj):
        return obj.get_item_name()
    get_item_name.short_description = 'Item'


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'updated_at', 'get_item_count', 'get_total')
    readonly_fields = ('user', 'created_at', 'updated_at')
    
    def get_item_count(self, obj):
        return obj.get_item_count()
    get_item_count.short_description = 'Items'
    
    def get_total(self, obj):
        return f"${obj.get_total()}"
    get_total.short_description = 'Total'


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'cart', 'item_type', 'quantity', 'get_total_price')
    list_filter = ('item_type',)
    
    def get_total_price(self, obj):
        return f"${obj.get_total_price()}"
    get_total_price.short_description = 'Total Price'

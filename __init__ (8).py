from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    # Home and menu
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('product/<str:item_type>/<slug:product_name>/', views.product_detail, name='product_detail'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Cart
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/add/<str:item_type>/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/add-from-detail/', views.add_to_cart_from_detail, name='add_to_cart_from_detail'),
    path('cart/update/<int:cart_item_id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:cart_item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/clear/', views.clear_cart, name='clear_cart'),
    
    # Checkout and orders
    path('checkout/', views.checkout, name='checkout'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),
    path('order/<int:order_id>/track/', views.track_order, name='track_order'),
    path('orders/history/', views.order_history, name='order_history'),
    
    # Admin views
    path('admin/orders/', views.admin_orders, name='admin_orders'),
    path('admin/order/<int:order_id>/update-status/', views.update_order_status, name='update_order_status'),
]

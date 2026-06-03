{% extends 'orders/base.html' %}

{% block title %}Shopping Cart - Pizza Takeout{% endblock %}

{% block content %}
<div class="container">
    <div class="cart-header">
        <h1>Shopping Cart</h1>
    </div>

    {% if cart_items %}
    <div class="cart-content">
        <div class="cart-items">
            {% for item in cart_items %}
            <div class="cart-item">
                <div class="cart-item-details">
                    <h3>
                        {% if item.item_type == 'PIZZA' %}
                            {{ item.pizza.name }} ({{ item.pizza.get_size_display }})
                        {% else %}
                            {{ item.drink.name }} ({{ item.drink.get_size_display }})
                        {% endif %}
                    </h3>
                    
                    {% if item.toppings.exists %}
                        <p class="cart-item-toppings">
                            <strong>Toppings:</strong>
                            {% for topping in item.toppings.all %}
                                {{ topping.name }}{% if not forloop.last %}, {% endif %}
                            {% endfor %}
                        </p>
                    {% endif %}
                    
                    <p class="cart-item-price">
                        Base: ${{ item.get_base_price }}
                        {% if item.get_toppings_price > 0 %}
                            + Toppings: ${{ item.get_toppings_price }}
                        {% endif %}
                    </p>
                </div>
                
                <div class="cart-item-actions">
                    <form method="post" action="{% url 'orders:update_cart_item' item.id %}" class="quantity-form">
                        {% csrf_token %}
                        <input type="number" name="quantity" value="{{ item.quantity }}" 
                               min="1" max="10" class="quantity-input">
                        <button type="submit" class="btn btn-small">Update</button>
                    </form>
                    
                    <p class="item-total">${{ item.get_total_price }}</p>
                    
                    <form method="post" action="{% url 'orders:remove_from_cart' item.id %}" class="remove-form">
                        {% csrf_token %}
                        <button type="submit" class="btn btn-danger btn-small">Remove</button>
                    </form>
                </div>
            </div>
            {% endfor %}
        </div>

        <div class="cart-summary">
            <h2>Order Summary</h2>
            <div class="summary-row">
                <span>Subtotal:</span>
                <span>${{ total }}</span>
            </div>
            <div class="summary-row summary-total">
                <span>Total:</span>
                <span>${{ total }}</span>
            </div>
            
            <a href="{% url 'orders:checkout' %}" class="btn btn-primary btn-block">Proceed to Checkout</a>
            <a href="{% url 'orders:menu' %}" class="btn btn-secondary btn-block">Continue Shopping</a>
            
            <form method="post" action="{% url 'orders:clear_cart' %}" style="margin-top: 10px;">
                {% csrf_token %}
                <button type="submit" class="btn btn-danger btn-block" 
                        onclick="return confirm('Are you sure you want to clear your cart?')">
                    Clear Cart
                </button>
            </form>
        </div>
    </div>
    {% else %}
    <div class="empty-cart">
        <div class="empty-icon">🛒</div>
        <h2>Your cart is empty</h2>
        <p>Add some delicious pizzas to get started!</p>
        <a href="{% url 'orders:menu' %}" class="btn btn-primary">Browse Menu</a>
    </div>
    {% endif %}
</div>
{% endblock %}

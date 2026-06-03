{% extends 'orders/base.html' %}
{% load static %}

{% block title %}{{ product_name }} - Pizza Takeout{% endblock %}

{% block content %}
<div class="product-detail-container">
    <div class="container">
        <a href="{% url 'orders:menu' %}" class="back-link">← Back to Menu</a>
        
        <div class="product-detail-grid">
            <!-- Image Gallery Section -->
            <div class="product-gallery">
                {% if main_image %}
                    <div class="main-image-container">
                        <img src="{{ main_image }}" alt="{{ product_name }}" id="main-product-image" class="main-product-image">
                    </div>
                    
                    {% if all_images|length > 1 %}
                    <div class="thumbnail-gallery">
                        {% for image in all_images %}
                        <img src="{{ image }}" alt="{{ product_name }}" 
                             class="thumbnail-image {% if forloop.first %}active{% endif %}"
                             onclick="changeMainImage('{{ image }}', this)">
                        {% endfor %}
                    </div>
                    {% endif %}
                {% else %}
                    <div class="main-image-placeholder">
                        <span style="font-size: 8rem;">{{ item_type|slice:":1" }}</span>
                    </div>
                {% endif %}
            </div>
            
            <!-- Product Info Section -->
            <div class="product-info">
                <h1>{{ product_name }}</h1>
                {% if description %}
                    <p class="product-description">{{ description }}</p>
                {% endif %}
                
                <form method="post" action="{% url 'orders:add_to_cart_from_detail' %}" class="product-detail-form">
                    {% csrf_token %}
                    <input type="hidden" name="item_type" value="{{ item_type }}">
                    <input type="hidden" name="product_name" value="{{ product_name }}">
                    
                    <!-- Size Selection -->
                    <div class="detail-size-section">
                        <h3>Select Size</h3>
                        <div class="detail-size-options">
                            {% for variant in variants %}
                            <label class="detail-size-option {% if forloop.first %}active{% endif %}">
                                <input type="radio" name="size" value="{{ variant.id }}" 
                                       data-price="{{ variant.base_price }}"
                                       {% if item_type == 'pizza' %}data-max-toppings="{{ variant.max_toppings }}"{% endif %}
                                       {% if forloop.first %}checked{% endif %}
                                       class="detail-size-radio">
                                <div class="size-info">
                                    <span class="size-name">{{ variant.size }}</span>
                                    <span class="size-price">${{ variant.base_price }}</span>
                                </div>
                            </label>
                            {% endfor %}
                        </div>
                    </div>
                    
                    <!-- Toppings (for pizzas only) -->
                    {% if item_type == 'pizza' %}
                    <div class="detail-toppings-section">
                        <h3>Customize Your Pizza <span class="topping-limit">(Max <span class="max-toppings-display">{{ variants.0.max_toppings }}</span>)</span></h3>
                        <div class="detail-toppings-grid">
                            {% for topping in toppings %}
                            <div class="detail-topping-option">
                                <input type="checkbox" name="toppings" value="{{ topping.id }}" 
                                       data-price="{{ topping.price }}"
                                       data-max="{{ variants.0.max_toppings }}"
                                       id="topping-{{ topping.id }}"
                                       class="detail-topping-input">
                                <label for="topping-{{ topping.id }}" class="topping-card">
                                    <span class="topping-name">{{ topping.name }}</span>
                                    <span class="topping-price">+${{ topping.price }}</span>
                                </label>
                            </div>
                            {% empty %}
                            <p style="color: var(--gray); grid-column: 1/-1;">No toppings available at the moment.</p>
                            {% endfor %}
                        </div>
                    </div>
                    {% endif %}
                    
                    <!-- Quantity -->
                    <div class="detail-quantity-section">
                        <h3>Quantity</h3>
                        <div class="quantity-controls">
                            <button type="button" class="qty-btn" onclick="changeQuantity(-1)">−</button>
                            <input type="number" name="quantity" value="1" min="1" max="10" 
                                   id="detail-quantity" class="qty-input" readonly>
                            <button type="button" class="qty-btn" onclick="changeQuantity(1)">+</button>
                        </div>
                    </div>
                    
                    <!-- Total Price -->
                    <div class="detail-price-section">
                        <div class="price-breakdown">
                            <span class="price-label">Total Price:</span>
                            <span class="total-price" id="total-price">${{ variants.0.base_price }}</span>
                        </div>
                    </div>
                    
                    <!-- Add to Cart Button -->
                    {% if user.is_authenticated %}
                        <button type="submit" class="btn btn-primary btn-large btn-block">
                            Add to Cart
                        </button>
                    {% else %}
                        <a href="{% url 'orders:login' %}?next={{ request.path }}" class="btn btn-secondary btn-large btn-block">
                            Login to Order
                        </a>
                    {% endif %}
                </form>
            </div>
        </div>
    </div>
</div>

<script>
// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    
    // Change main image
    window.changeMainImage = function(imageUrl, thumbnail) {
        const mainImg = document.getElementById('main-product-image');
        if (mainImg) {
            mainImg.src = imageUrl;
            document.querySelectorAll('.thumbnail-image').forEach(img => img.classList.remove('active'));
            thumbnail.classList.add('active');
        }
    };

    // Quantity controls
    window.changeQuantity = function(delta) {
        const input = document.getElementById('detail-quantity');
        let value = parseInt(input.value) + delta;
        if (value >= 1 && value <= 10) {
            input.value = value;
            updateTotalPrice();
        }
    };

    // Update total price
    function updateTotalPrice() {
        const selectedSize = document.querySelector('.detail-size-radio:checked');
        if (!selectedSize) return;
        
        const basePrice = parseFloat(selectedSize.dataset.price) || 0;
        const quantity = parseInt(document.getElementById('detail-quantity').value) || 1;
        
        let toppingsPrice = 0;
        document.querySelectorAll('.detail-topping-input:checked').forEach(topping => {
            const price = parseFloat(topping.dataset.price) || 0;
            toppingsPrice += price;
        });
        
        const total = (basePrice + toppingsPrice) * quantity;
        const priceElement = document.getElementById('total-price');
        if (priceElement) {
            priceElement.textContent = '$' + total.toFixed(2);
        }
    }

    // Size selection with visual feedback
    document.querySelectorAll('.detail-size-option').forEach(option => {
        option.addEventListener('click', function() {
            const radio = this.querySelector('.detail-size-radio');
            if (radio && !radio.checked) {
                radio.checked = true;
                radio.dispatchEvent(new Event('change'));
            }
        });
    });

    // Size radio change handler
    document.querySelectorAll('.detail-size-radio').forEach(radio => {
        radio.addEventListener('change', function() {
            // Update visual active state
            document.querySelectorAll('.detail-size-option').forEach(opt => opt.classList.remove('active'));
            this.closest('.detail-size-option').classList.add('active');
            
            // Update max toppings display if pizza
            const maxToppings = this.dataset.maxToppings;
            const maxDisplay = document.querySelector('.max-toppings-display');
            if (maxToppings && maxDisplay) {
                maxDisplay.textContent = maxToppings;
                
                // Reset topping limits
                const checkedCount = document.querySelectorAll('.detail-topping-input:checked').length;
                document.querySelectorAll('.detail-topping-input').forEach(input => {
                    input.dataset.max = maxToppings;
                    if (checkedCount >= parseInt(maxToppings)) {
                        input.disabled = !input.checked;
                    } else {
                        input.disabled = false;
                    }
                });
            }
            
            updateTotalPrice();
        });
    });

    // Topping selection with limit enforcement
    document.querySelectorAll('.detail-topping-input').forEach(input => {
        input.addEventListener('change', function() {
            const maxToppings = parseInt(this.dataset.max) || 999;
            const checked = document.querySelectorAll('.detail-topping-input:checked').length;
            
            // Enforce max toppings limit
            if (checked >= maxToppings) {
                document.querySelectorAll('.detail-topping-input:not(:checked)').forEach(unchecked => {
                    unchecked.disabled = true;
                });
            } else {
                document.querySelectorAll('.detail-topping-input').forEach(inp => {
                    inp.disabled = false;
                });
            }
            
            updateTotalPrice();
        });
    });

    // Initialize price on page load
    updateTotalPrice();
});
</script>
{% endblock %}

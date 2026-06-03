{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Pizza Takeout{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'orders/css/style.css' %}?v=20260216133000">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <nav class="navbar">
        <div class="container">
            <a href="{% url 'orders:index' %}" class="logo">🍕 Pizza Takeout</a>
            
            <button class="mobile-menu-toggle" id="mobileMenuToggle" aria-label="Toggle menu">
                <span></span>
                <span></span>
                <span></span>
            </button>
            
            <ul class="nav-links" id="navLinks">
                <li><a href="{% url 'orders:index' %}">Home</a></li>
                <li><a href="{% url 'orders:menu' %}">Menu</a></li>
                {% if user.is_authenticated %}
                    <li><a href="{% url 'orders:view_cart' %}" class="cart-link">
                        🛒 Cart
                        {% if user.cart.get_item_count %}
                            <span class="cart-badge">{{ user.cart.get_item_count }}</span>
                        {% endif %}
                    </a></li>
                    <li><a href="{% url 'orders:order_history' %}">My Orders</a></li>
                    {% if user.is_staff %}
                        <li><a href="{% url 'orders:admin_orders' %}">Manage Orders</a></li>
                    {% endif %}
                    <li><a href="{% url 'orders:logout' %}">Logout ({{ user.username }})</a></li>
                {% else %}
                    <li><a href="{% url 'orders:login' %}">Login</a></li>
                    <li><a href="{% url 'orders:register' %}">Register</a></li>
                {% endif %}
            </ul>
        </div>
    </nav>

    {% if messages %}
        <div class="messages-container">
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }}">
                    {{ message }}
                    <button class="close-btn" onclick="this.parentElement.remove()">×</button>
                </div>
            {% endfor %}
        </div>
    {% endif %}

    <main class="main-content">
        {% block content %}{% endblock %}
    </main>

    <footer class="footer">
        <div class="container">
            <p>&copy; 2026 Pizza Takeout. All rights reserved.</p>
            <p>Built with Django | Order Status Tracking Available</p>
        </div>
    </footer>

    <script>
        // Mobile menu toggle
        const mobileMenuToggle = document.getElementById('mobileMenuToggle');
        const navLinks = document.getElementById('navLinks');
        
        if (mobileMenuToggle) {
            mobileMenuToggle.addEventListener('click', function() {
                this.classList.toggle('active');
                navLinks.classList.toggle('active');
                document.body.classList.toggle('menu-open');
            });
            
            // Close menu when clicking on a link
            navLinks.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => {
                    mobileMenuToggle.classList.remove('active');
                    navLinks.classList.remove('active');
                    document.body.classList.remove('menu-open');
                });
            });
            
            // Close menu when clicking outside
            document.addEventListener('click', function(event) {
                if (!event.target.closest('.navbar')) {
                    mobileMenuToggle.classList.remove('active');
                    navLinks.classList.remove('active');
                    document.body.classList.remove('menu-open');
                }
            });
        }
    </script>
    <script src="{% static 'orders/js/script.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>

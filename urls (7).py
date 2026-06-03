{% extends 'orders/base.html' %}

{% block title %}Track Order #{{ order.id }} - Pizza Takeout{% endblock %}

{% block content %}
<div class="container">
    <div class="track-header">
        <h1>Track Order #{{ order.id }}</h1>
        <p class="track-subtitle">Follow your order's journey from kitchen to your door</p>
    </div>

    <div class="track-content">
        {% if is_cancelled %}
        <div class="cancelled-notice">
            <div class="cancelled-icon">❌</div>
            <h2>Order Cancelled</h2>
            <p>This order has been cancelled.</p>
            <a href="{% url 'orders:menu' %}" class="btn btn-primary">Place New Order</a>
        </div>
        {% else %}
        <div class="order-tracker">
            {% for stage in stages %}
            <div class="tracker-stage {% if stage.completed %}completed{% endif %} {% if stage.active %}active{% endif %}">
                <div class="stage-icon">
                    {% if stage.completed %}
                        ✓
                    {% else %}
                        {{ forloop.counter }}
                    {% endif %}
                </div>
                <div class="stage-info">
                    <h3>{{ stage.label }}</h3>
                    {% if stage.active %}
                        <p class="stage-status">In Progress</p>
                    {% elif stage.completed %}
                        <p class="stage-status">Completed</p>
                    {% else %}
                        <p class="stage-status">Pending</p>
                    {% endif %}
                </div>
                {% if not forloop.last %}
                <div class="stage-connector {% if stage.completed %}completed{% endif %}"></div>
                {% endif %}
            </div>
            {% endfor %}
        </div>

        <div class="order-summary-box">
            <h2>Order Details</h2>
            <div class="summary-details">
                <div class="detail-row">
                    <strong>Order ID:</strong>
                    <span>#{{ order.id }}</span>
                </div>
                <div class="detail-row">
                    <strong>Order Date:</strong>
                    <span>{{ order.created_at|date:"F d, Y - g:i A" }}</span>
                </div>
                <div class="detail-row">
                    <strong>Status:</strong>
                    <span class="order-status status-{{ order.status|lower }}">{{ order.get_status_display }}</span>
                </div>
                <div class="detail-row">
                    <strong>Total:</strong>
                    <span>${{ order.total_price }}</span>
                </div>
                <div class="detail-row">
                    <strong>Delivery Address:</strong>
                    <span>{{ order.delivery_address|linebreaks }}</span>
                </div>
            </div>
        </div>

        <div class="track-actions">
            <a href="{% url 'orders:order_detail' order.id %}" class="btn btn-primary">View Full Order</a>
            <a href="{% url 'orders:order_history' %}" class="btn btn-secondary">Back to Orders</a>
            <button onclick="location.reload()" class="btn btn-secondary">Refresh Status</button>
        </div>
        {% endif %}
    </div>
</div>

{% if not is_cancelled %}
<script>
// Auto-refresh every 30 seconds to check for status updates
setTimeout(function() {
    location.reload();
}, 30000);
</script>
{% endif %}
{% endblock %}

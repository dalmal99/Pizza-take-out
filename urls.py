{% extends 'orders/base.html' %}

{% block title %}Manage Orders - Pizza Takeout{% endblock %}

{% block content %}
<div class="container">
    <div class="admin-header">
        <h1>Manage Orders</h1>
        <p>View and update order statuses</p>
    </div>

    <div class="admin-filters">
        <a href="{% url 'orders:admin_orders' %}" class="filter-btn {% if not selected_status %}active{% endif %}">All Orders</a>
        {% for status_code, status_name in status_choices %}
            <a href="{% url 'orders:admin_orders' %}?status={{ status_code }}" 
               class="filter-btn {% if selected_status == status_code %}active{% endif %}">
                {{ status_name }}
            </a>
        {% endfor %}
    </div>

    {% if orders %}
    <div class="admin-orders-table">
        <table class="orders-table">
            <thead>
                <tr>
                    <th>Order ID</th>
                    <th>Customer</th>
                    <th>Date</th>
                    <th>Status</th>
                    <th>Total</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {% for order in orders %}
                <tr>
                    <td><strong>#{{ order.id }}</strong></td>
                    <td>{{ order.user.username }}</td>
                    <td>{{ order.created_at|date:"M d, Y g:i A" }}</td>
                    <td>
                        <span class="order-status status-{{ order.status|lower }}">
                            {{ order.get_status_display }}
                        </span>
                    </td>
                    <td>${{ order.total_price }}</td>
                    <td>
                        <div class="admin-actions">
                            <a href="{% url 'orders:order_detail' order.id %}" class="btn btn-small">View</a>
                            
                            <form method="post" action="{% url 'orders:update_order_status' order.id %}" 
                                  class="inline-form">
                                {% csrf_token %}
                                <select name="status" class="status-select" onchange="this.form.submit()">
                                    {% for status_code, status_name in status_choices %}
                                        <option value="{{ status_code }}" 
                                                {% if order.status == status_code %}selected{% endif %}>
                                            {{ status_name }}
                                        </option>
                                    {% endfor %}
                                </select>
                            </form>
                        </div>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% else %}
    <div class="empty-state">
        <p>No orders found.</p>
    </div>
    {% endif %}
</div>
{% endblock %}

{% extends 'orders/base.html' %}

{% block title %}Register - Pizza Takeout{% endblock %}

{% block content %}
<div class="auth-container">
    <div class="auth-card">
        <h1>Create Account</h1>
        <p class="auth-subtitle">Join us to start ordering delicious pizzas!</p>
        
        <form method="post" class="auth-form">
            {% csrf_token %}
            
            {% if form.non_field_errors %}
                <div class="form-errors">
                    {{ form.non_field_errors }}
                </div>
            {% endif %}
            
            <div class="form-group">
                <label for="{{ form.username.id_for_label }}">Username:</label>
                {{ form.username }}
                {% if form.username.errors %}
                    <div class="field-errors">{{ form.username.errors }}</div>
                {% endif %}
                <small class="form-help">{{ form.username.help_text }}</small>
            </div>
            
            <div class="form-group">
                <label for="{{ form.password1.id_for_label }}">Password:</label>
                {{ form.password1 }}
                {% if form.password1.errors %}
                    <div class="field-errors">{{ form.password1.errors }}</div>
                {% endif %}
                <small class="form-help">{{ form.password1.help_text }}</small>
            </div>
            
            <div class="form-group">
                <label for="{{ form.password2.id_for_label }}">Confirm Password:</label>
                {{ form.password2 }}
                {% if form.password2.errors %}
                    <div class="field-errors">{{ form.password2.errors }}</div>
                {% endif %}
            </div>
            
            <button type="submit" class="btn btn-primary btn-block">Register</button>
        </form>
        
        <p class="auth-switch">
            Already have an account? <a href="{% url 'orders:login' %}">Login here</a>
        </p>
    </div>
</div>
{% endblock %}

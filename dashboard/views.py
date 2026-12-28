from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

@staff_member_required
def dashboard_home_view(request):
    """Render the custom Web Admin Dashboard landing page (separate from Django admin)."""
    modules = [
        {'title': 'Customers', 'description': 'Manage registered student and client accounts.'},
        {'title': 'Assignment Orders', 'description': 'Track, assign, and review assignment orders.'},
        {'title': 'Payments', 'description': 'Monitor transactions, invoices, and payment statuses.'},
        {'title': 'Contact Enquiries', 'description': 'Review and respond to incoming enquiries.'},
        {'title': 'Services', 'description': 'Configure assignment categories and academic services.'},
        {'title': 'Pricing', 'description': 'Manage pricing tiers, word-count rates, and urgency fees.'},
    ]
    return render(request, 'dashboard/index.html', {'modules': modules})

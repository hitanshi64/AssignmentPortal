from django.shortcuts import render


def order_home_view(request):
    """Render the Assignment Orders module landing page (Week 1 foundation)."""
    return render(request, 'orders/index.html')

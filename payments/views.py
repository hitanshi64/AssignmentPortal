from django.shortcuts import render


def payment_home_view(request):
    """Render the Payments module placeholder page (Week 1 foundation)."""
    return render(request, 'payments/index.html')

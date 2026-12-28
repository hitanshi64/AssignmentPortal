from django.shortcuts import render


def home_view(request):
    """Render the public Assignment Portal homepage."""
    return render(request, 'content/home.html')


def services_view(request):
    """Render the public services overview page."""
    return render(request, 'content/services.html')


def about_view(request):
    """Render the public About Us page."""
    return render(request, 'content/about.html')


def pricing_view(request):
    """Render the pricing overview page."""
    return render(request, 'content/pricing.html')

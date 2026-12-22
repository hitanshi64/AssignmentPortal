from django.shortcuts import render


def contact_home_view(request):
    """Render the Contact Enquiries page (Week 1 foundation)."""
    return render(request, 'contact/index.html')

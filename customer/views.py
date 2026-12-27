from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import CustomerLoginForm, CustomerRegistrationForm


def register_view(request):
    """Register a new customer account using Django's built-in User hashing."""
    if request.user.is_authenticated:
        return redirect('customer:profile')

    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user, _ = form.save()
            login(request, user)
            messages.success(request, 'Welcome! Your customer account has been created.')
            return redirect('customer:profile')
    else:
        form = CustomerRegistrationForm()

    return render(request, 'customer/register.html', {'form': form})


def login_view(request):
    """Authenticate and log in a customer using email and password."""
    if request.user.is_authenticated:
        return redirect('customer:profile')

    if request.method == 'POST':
        form = CustomerLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Logged in successfully.')
                next_url = request.GET.get('next')
                if next_url and url_has_allowed_host_and_scheme(next_url,
                                                                allowed_hosts={request.get_host()},
                                                                require_https=request.is_secure(),
                                                                ):
                        return redirect(next_url)
                return redirect('customer:profile')
            messages.error(request, 'Invalid email or password.')
    else:
        form = CustomerLoginForm()

    return render(request, 'customer/login.html', {'form': form})


@require_POST
def logout_view(request):
    """Log out the current user via POST request."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('content:home')


@login_required
def profile_view(request):
    """Display the authenticated customer's account details."""
    profile = getattr(request.user, 'customer_profile', None)
    return render(request, 'customer/profile.html', {'profile': profile})

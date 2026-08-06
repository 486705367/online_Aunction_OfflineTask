from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import (
    SellerApprovalRequestForm,
    UserLoginForm,
    UserProfileForm,
    UserRegistrationForm,
)


def register_view(request):
    """
    Register a new buyer account.
    """

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":

        form = UserRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                "Registration completed successfully."
            )

            return redirect("accounts:dashboard")

    else:

        form = UserRegistrationForm()

    context = {
        "form": form,
        "title": "Register",
    }

    return render(
        request,
        "accounts/register.html",
        context,
    )

def login_view(request):
    """
    Authenticate user.
    """

    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    form = UserLoginForm(
        request,
        data=request.POST or None,
    )

    if request.method == "POST":

        if form.is_valid():

            login(
                request,
                form.get_user(),
            )

            messages.success(
                request,
                "Welcome back!"
            )

            return redirect(
                "accounts:dashboard"
            )

    context = {
        "form": form,
        "title": "Login",
    }

    return render(
        request,
        "accounts/login.html",
        context,
    )



@login_required
def logout_view(request):
    """
    Logout current user.
    """

    logout(request)

    messages.info(
        request,
        "You have been logged out."
    )

    return redirect("accounts:login")


@login_required
def dashboard_view(request):
    """
    Display the authenticated user's dashboard.
    """

    profile = request.user.profile

    context = {
        "title": "Dashboard",
        "profile": profile,
    }

    return render(
        request,
        "accounts/dashboard.html",
        context,
    )

@login_required
def profile_update_view(request):
    """
    Update the authenticated user's profile.
    """

    profile = request.user.profile

    if request.method == "POST":

        form = UserProfileForm(
            request.POST,
            instance=profile,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Profile updated successfully."
            )

            return redirect(
                "accounts:dashboard"
            )

    else:

        form = UserProfileForm(
            instance=profile
        )

    context = {
        "title": "Update Profile",
        "form": form,
    }

    return render(
        request,
        "accounts/profile_update.html",
        context,
    )


@login_required
def seller_request_view(request):
    """
    Submit a seller approval request.
    """

    profile = request.user.profile

    if (
        profile.seller_status
        != profile.SellerStatus.NOT_REQUESTED
    ):

        messages.warning(
            request,
            "Seller request already submitted."
        )

        return redirect(
            "accounts:dashboard"
        )

    if request.method == "POST":

        form = SellerApprovalRequestForm(
            request.POST,
            instance=profile,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Seller request submitted successfully."
            )

            return redirect(
                "accounts:dashboard"
            )

    else:

        form = SellerApprovalRequestForm(
            instance=profile
        )

    context = {
        "title": "Seller Approval",
        "form": form,
    }

    return render(
        request,
        "accounts/seller_request.html",
        context,
    )



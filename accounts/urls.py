"""
accounts/urls.py

URL routing for the Accounts application.
"""

from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [

    # Authentication
    path(
        "register/",
        views.register_view,
        name="register",
    ),

    path(
        "login/",
        views.login_view,
        name="login",
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout",
    ),

    # Dashboard
    path(
        "dashboard/",
        views.dashboard_view,
        name="dashboard",
    ),

    # Profile
    path(
        "profile/update/",
        views.profile_update_view,
        name="profile-update",
    ),

    # Seller Approval
    path(
        "seller/request/",
        views.seller_request_view,
        name="seller-request",
    ),
]
"""
accounts/models.py

User authentication, profiles, seller approval workflow,
and role-related information.
"""

from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.db.models import Q


# ============================================================
# USER MODEL
# ============================================================

class User(AbstractUser):
    """
    Account identity and authentication record.
    """

    class Role(models.TextChoices):
        BUYER = "BUYER", "Buyer"
        ADMIN = "ADMIN", "Administrator"

    email = models.EmailField(
        unique=True
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.BUYER,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    class Meta:
        indexes = [
            models.Index(fields=["created_at"]),
            models.Index(fields=["is_active"]),
            models.Index(fields=["role"]),
        ]

    def __str__(self):
        return self.email


# ============================================================
# USER PROFILE
# ============================================================

class UserProfile(models.Model):
    """
    Additional buyer/seller details.
    """

    class SellerStatus(models.TextChoices):
        NOT_REQUESTED = "NOT_REQUESTED", "Not Requested"
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"
        SUSPENDED = "SUSPENDED", "Suspended"

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )

    display_name = models.CharField(
        max_length=120
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
    )

    address_summary = models.CharField(
        max_length=255,
        blank=True,
    )

    seller_status = models.CharField(
        max_length=20,
        choices=SellerStatus.choices,
        default=SellerStatus.NOT_REQUESTED,
        db_index=True,
    )

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(5),
        ],
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        indexes = [
            models.Index(fields=["seller_status"]),
            models.Index(fields=["created_at"]),
        ]

        constraints = [

            models.CheckConstraint(
                check=Q(rating__gte=0),
                name="rating_gte_zero",
            ),

            models.CheckConstraint(
                check=Q(rating__lte=5),
                name="rating_lte_five",
            ),
        ]

    def clean(self):
        """
        Business rule validation.
        """

        if self.seller_status == self.SellerStatus.APPROVED:

            if not self.phone:
                raise ValidationError(
                    "Approved sellers must provide a phone number."
                )

    def __str__(self):
        return self.display_name
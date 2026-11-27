from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class Tour(models.Model):
    CATEGORY_CHOICES = [
        ("nature", "Nature"),
        ("historical", "Historical"),
        ("adventure", "Adventure"),
        ("cultural", "Cultural"),
    ]

    SEASON_CHOICES = [
        ("spring", "Spring"),
        ("summer", "Summer"),
        ("autumn", "Autumn"),
        ("winter", "Winter"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    city = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    season = models.CharField(max_length=20, choices=SEASON_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField()
    image = models.ImageField(upload_to="tours/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["city"]),
            models.Index(fields=["category"]),
            models.Index(fields=["season"]),
        ]

    def __str__(self):
        return f"{self.title} - {self.city}"

    @property
    def average_rating(self):
        result = self.reviews.aggregate(avg=models.Avg("rating"))
        return round(result["avg"], 2) if result["avg"] else 0

    @property
    def remaining_capacity(self):
        booked = self.bookings.filter(status=Booking.STATUS_CONFIRMED).aggregate(
            total=models.Sum("guests")
        )["total"] or 0
        return self.capacity - booked


class Booking(models.Model):
    STATUS_PENDING = "PENDING"
    STATUS_CONFIRMED = "CONFIRMED"
    STATUS_CANCELED = "CANCELED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_CANCELED, "Canceled"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    tour = models.ForeignKey(
        Tour,
        on_delete=models.CASCADE,
        related_name="bookings",
    )
    guests = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_CONFIRMED
    )

    class Meta:
        ordering = ["-booked_at"]

    def __str__(self):
        return f"Booking #{self.pk} - {self.user.username} - {self.tour.title}"


class Review(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    tour = models.ForeignKey(
        Tour,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    rating = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        unique_together = ("user", "tour")

    def __str__(self):
        return f"Review by {self.user.username} - {self.tour.title} ({self.rating}/5)"
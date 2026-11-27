from django.contrib import admin

from tours.models import Tour, Booking, Review


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "city", "category", "season", "price", "capacity", "average_rating")
    list_filter = ("category", "season", "city")
    search_fields = ("title", "city", "description")
    ordering = ("-created_at",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "tour", "guests", "status", "booked_at")
    list_filter = ("status",)
    search_fields = ("user__username", "tour__title")
    ordering = ("-booked_at",)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "tour", "rating", "created_at")
    list_filter = ("rating",)
    search_fields = ("user__username", "tour__title", "comment")
    ordering = ("-created_at",)
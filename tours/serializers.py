from rest_framework import serializers

from tours.models import Tour, Booking, Review


class TourSerializer(serializers.ModelSerializer):
    average_rating = serializers.ReadOnlyField()
    remaining_capacity = serializers.ReadOnlyField()

    class Meta:
        model = Tour
        fields = [
            "id",
            "title",
            "description",
            "city",
            "category",
            "season",
            "price",
            "capacity",
            "image",
            "average_rating",
            "remaining_capacity",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class BookingSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")
    tour_title = serializers.ReadOnlyField(source="tour.title")

    class Meta:
        model = Booking
        fields = [
            "id",
            "user",
            "tour",
            "tour_title",
            "guests",
            "status",
            "booked_at",
        ]
        read_only_fields = ["id", "user", "status", "booked_at"]


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Review
        fields = [
            "id",
            "user",
            "tour",
            "rating",
            "comment",
            "created_at",
        ]
        read_only_fields = ["id", "user", "created_at"]

    def validate(self, attrs):
        request = self.context.get("request")
        if request and request.method == "POST":
            user = request.user
            tour = attrs.get("tour")
            if Review.objects.filter(user=user, tour=tour).exists():
                raise serializers.ValidationError(
                    "You have already reviewed this tour."
                )
        return attrs
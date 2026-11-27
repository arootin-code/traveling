from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from tours.models import Tour, Booking, Review


class TourTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice", email="alice@example.com", password="pass12345"
        )
        self.client.force_authenticate(user=self.user)

    def test_list_tours(self):
        Tour.objects.create(
            title="Tehran Tour", city="Tehran", category="nature",
            season="spring", price=100000, capacity=10,
        )
        response = self.client.get("/api/tours/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_create_tour_requires_auth(self):
        self.client.force_authenticate(user=None)
        response = self.client.post("/api/tours/", {
            "title": "X", "city": "X", "category": "nature",
            "season": "spring", "price": 100, "capacity": 5,
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_filter_by_city(self):
        Tour.objects.create(title="A", city="Tehran", category="nature", season="spring", price=100, capacity=5)
        Tour.objects.create(title="B", city="Shiraz", category="nature", season="spring", price=100, capacity=5)
        response = self.client.get("/api/tours/?city=Tehran")
        self.assertEqual(response.data["count"], 1)


class BookingTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice", email="alice@example.com", password="pass12345"
        )
        self.other = User.objects.create_user(
            username="bob", email="bob@example.com", password="pass12345"
        )
        self.tour = Tour.objects.create(
            title="Test Tour", city="Tehran", category="nature",
            season="spring", price=100000, capacity=5,
        )
        self.client.force_authenticate(user=self.user)

    def test_create_booking_success(self):
        response = self.client.post("/api/bookings/", {
            "tour": self.tour.id, "guests": 3,
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(Booking.objects.first().user, self.user)

    def test_booking_exceeds_capacity(self):
        self.client.post("/api/bookings/", {"tour": self.tour.id, "guests": 4})
        response = self.client.post("/api/bookings/", {"tour": self.tour.id, "guests": 3})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Booking.objects.count(), 1)

    def test_user_cannot_see_other_bookings(self):
        Booking.objects.create(user=self.other, tour=self.tour, guests=2)
        response = self.client.get("/api/bookings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 0)

class ReviewTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice", email="alice@example.com", password="pass12345"
        )
        self.tour = Tour.objects.create(
            title="Test Tour", city="Tehran", category="nature",
            season="spring", price=100000, capacity=5,
        )
        self.client.force_authenticate(user=self.user)

    def test_create_review_success(self):
        response = self.client.post("/api/reviews/", {
            "tour": self.tour.id, "rating": 5, "comment": "Great!",
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Review.objects.count(), 1)

    def test_duplicate_review_rejected(self):
        self.client.post("/api/reviews/", {"tour": self.tour.id, "rating": 5})
        response = self.client.post("/api/reviews/", {"tour": self.tour.id, "rating": 4})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_average_rating_updates(self):
        Review.objects.create(user=self.user, tour=self.tour, rating=4)
        self.assertEqual(self.tour.average_rating, 4.0)

class AuthTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="alice", email="alice@example.com", password="pass12345"
        )
        self.tour = Tour.objects.create(
            title="Test Tour", city="Tehran", category="nature",
            season="spring", price=100000, capacity=5,
        )

    def test_anonymous_can_read_tours(self):
        response = self.client.get("/api/tours/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_cannot_create_booking(self):
        response = self.client.post("/api/bookings/", {
            "tour": self.tour.id, "guests": 2,
        })
        self.assertIn(response.status_code, [401, 403])
        self.assertEqual(Booking.objects.count(), 0)

    def test_authenticated_user_can_create_booking(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post("/api/bookings/", {
            "tour": self.tour.id, "guests": 2,
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
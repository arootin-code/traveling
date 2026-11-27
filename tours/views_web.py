from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from tours.models import Tour, Booking, Review
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from tours.models import Tour, Booking, Review


def tour_list(request):
    tours = Tour.objects.all()

    city = request.GET.get("city", "").strip()
    category = request.GET.get("category", "").strip()
    season = request.GET.get("season", "").strip()
    search = request.GET.get("search", "").strip()

    if city:
        tours = tours.filter(city__icontains=city)
    if category:
        tours = tours.filter(category=category)
    if season:
        tours = tours.filter(season=season)
    if search:
        tours = tours.filter(title__icontains=search)

    context = {
        "tours": tours,
        "city": city,
        "category": category,
        "season": season,
        "search": search,
        "categories": Tour.CATEGORY_CHOICES,
        "seasons": Tour.SEASON_CHOICES,
    }
    return render(request, "tours/tour_list.html", context)


def tour_detail(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    reviews = tour.reviews.select_related("user").all()
    user_booking = None
    if request.user.is_authenticated:
        user_booking = tour.bookings.filter(user=request.user).first()

    context = {
        "tour": tour,
        "reviews": reviews,
        "user_booking": user_booking,
    }
    return render(request, "tours/tour_detail.html", context)




def my_bookings(request):
    return render(request, "tours/my_bookings.html")

def login_page(request):
    return render(request, "tours/login.html")


def register_page(request):
    return render(request, "tours/register.html")
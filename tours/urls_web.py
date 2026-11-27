from django.urls import path

from tours import views_web

app_name = "tours_web"

urlpatterns = [
    path("tours/", views_web.tour_list, name="tour_list"),
    path("tours/<int:pk>/", views_web.tour_detail, name="tour_detail"),
    path("my-bookings/", views_web.my_bookings, name="my_bookings"),
    path("login/", views_web.login_page, name="login"),
    path("register/", views_web.register_page, name="register"),
]
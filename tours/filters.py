from django.db import models
import django_filters

from tours.models import Tour


class TourFilter(django_filters.FilterSet):
    city = django_filters.CharFilter(lookup_expr="icontains")
    category = django_filters.CharFilter(lookup_expr="iexact")
    season = django_filters.CharFilter(lookup_expr="iexact")
    min_price = django_filters.NumberFilter(field_name="price", lookup_expr="gte")
    max_price = django_filters.NumberFilter(field_name="price", lookup_expr="lte")
    min_rating = django_filters.NumberFilter(method="filter_min_rating")

    class Meta:
        model = Tour
        fields = ["city", "category", "season", "min_price", "max_price", "min_rating"]

    def filter_min_rating(self, queryset, name, value):
        return queryset.annotate(
            avg_rating=models.Avg("reviews__rating")
        ).filter(avg_rating__gte=value)
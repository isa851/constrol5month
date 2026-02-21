import django_filters
from app.base.models import Task

class TaskFilter(django_filters.FilterSet):
    is_done = django_filters.BooleanFilter(method="filter_is_done")
    priority = django_filters.NumberFilter(method="filter_priority")
    search = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = Task
        fields = [] 

    def filter_is_done(self, queryset, name, value):
        return queryset.filter(is_done=value)

    def filter_priority(self, queryset, name, value):
        return queryset.filter(priority=value)
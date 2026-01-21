from django.core.cache import cache

from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer
from .pagination import StandartPagination
from .filters import TaskFilter
from .cache import build_cache_key


class TaskViewSet(
    GenericViewSet,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
):
    serializer_class = TaskSerializer
    pagination_class = StandartPagination
    filterset_class = TaskFilter
    search_fields = ("title",)
    ordering = ("-created_at",)
    lookup_field = "id"
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Task.objects
            .filter(owner=self.request.user)
        )

    # список
    def list(self, request, *args, **kwargs):
        key = build_cache_key("tasks:list", request)
        cached = cache.get(key)
        if cached is not None:
            return Response(cached)

        response = super().list(request, *args, **kwargs)
        cache.set(key, response.data, timeout=60)
        return response

    # 
    def retrieve(self, request, *args, **kwargs):
        key = build_cache_key("tasks:detail", request)
        cached = cache.get(key)
        if cached is not None:
            return Response(cached)

        response = super().retrieve(request, *args, **kwargs)
        cache.set(key, response.data, timeout=300)
        return response

    # тут читаем
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        cache.delete_pattern("tasks:*")

    # обновление
    def perform_update(self, serializer):
        serializer.save()
        cache.delete_pattern("tasks:*")

    # удаление
    def perform_destroy(self, instance):
        instance.delete()
        cache.delete_pattern("tasks:*")

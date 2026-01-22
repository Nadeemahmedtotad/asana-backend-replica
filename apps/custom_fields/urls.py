from django.urls import path
from apps.custom_fields.views import (
    CustomFieldListCreateView,
    TaskCustomFieldListView,
    TaskCustomFieldSetView,
)

urlpatterns = [
    path("custom_fields", CustomFieldListCreateView.as_view()),
    path("tasks/<str:task_gid>/custom_fields", TaskCustomFieldListView.as_view()),
    path(
        "tasks/<str:task_gid>/custom_fields/<str:custom_field_gid>",
        TaskCustomFieldSetView.as_view(),
    ),
]

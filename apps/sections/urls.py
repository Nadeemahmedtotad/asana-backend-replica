from django.urls import path
from apps.sections.views import (
    SectionListCreateView,
    SectionAddTaskView,
    SectionRemoveTaskView,
)


urlpatterns = [
    path("projects/<str:project_gid>/sections", SectionListCreateView.as_view()),
    path("sections/<str:section_gid>/addTask", SectionAddTaskView.as_view()),
    path("sections/<str:section_gid>/removeTask", SectionRemoveTaskView.as_view()),
]

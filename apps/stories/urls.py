from django.urls import path
from apps.stories.views import StoryListCreateView

urlpatterns = [
    path("tasks/<str:task_gid>/stories", StoryListCreateView.as_view()),
]

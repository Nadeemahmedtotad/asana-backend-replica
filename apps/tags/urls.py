from django.urls import path
from apps.tags.views import TagListCreateView

urlpatterns = [
    path("workspaces/<str:workspace_gid>/tags", TagListCreateView.as_view()),
]

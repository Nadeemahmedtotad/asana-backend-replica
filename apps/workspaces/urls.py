from django.urls import path

from .views import (
    WorkspacesListView,
    WorkspaceDetailView,
    UserWorkspacesView,
)


urlpatterns = [
    # Specific workspace detail must come before the collection route
    path("workspaces/<str:workspace_gid>/", WorkspaceDetailView.as_view(), name="workspace-detail"),
    path("workspaces/", WorkspacesListView.as_view(), name="workspaces-list"),

    # User-scoped workspaces
    path("users/<str:user_gid>/workspaces/", UserWorkspacesView.as_view(), name="user-workspaces"),
]

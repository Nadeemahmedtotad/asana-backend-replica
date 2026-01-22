from django.urls import path

from .views import ProjectsListCreateView, ProjectDetailView


urlpatterns = [
	path("projects/", ProjectsListCreateView.as_view(), name="projects-list-create"),
	path("projects/<str:project_gid>/", ProjectDetailView.as_view(), name="project-detail"),
]


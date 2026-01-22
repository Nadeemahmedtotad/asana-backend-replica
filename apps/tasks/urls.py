from django.urls import path
from apps.tasks.views import TaskListCreateView, TaskDetailView
from apps.tasks.views import (
    TaskAddFollowersView,
    TaskRemoveFollowersView,
    TaskFollowersListView,
)

from apps.tasks.views import (
    TaskAddDependenciesView,
    TaskRemoveDependenciesView,
    TaskDependenciesListView,
)

from apps.tasks.views import (
    TaskAddTagView,
    TaskRemoveTagView,
    TaskTagsListView,
)




urlpatterns = [
    path("tasks", TaskListCreateView.as_view()),
    path("tasks/<str:task_gid>", TaskDetailView.as_view()),
]

urlpatterns += [
    path("tasks/<str:task_gid>/addFollowers", TaskAddFollowersView.as_view()),
    path("tasks/<str:task_gid>/removeFollowers", TaskRemoveFollowersView.as_view()),
    path("tasks/<str:task_gid>/followers", TaskFollowersListView.as_view()),
]

urlpatterns += [
    path("tasks/<str:task_gid>/addDependencies", TaskAddDependenciesView.as_view()),
    path("tasks/<str:task_gid>/removeDependencies", TaskRemoveDependenciesView.as_view()),
    path("tasks/<str:task_gid>/dependencies", TaskDependenciesListView.as_view()),
]


urlpatterns += [
    path("tasks/<str:task_gid>/addTag", TaskAddTagView.as_view()),
    path("tasks/<str:task_gid>/removeTag", TaskRemoveTagView.as_view()),
    path("tasks/<str:task_gid>/tags", TaskTagsListView.as_view()),
]

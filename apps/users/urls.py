from django.urls import path
from apps.users.views import UserDetailView,UserListView, UserMeView

urlpatterns = [
    path("users", UserListView.as_view()),
    path("users/me", UserMeView.as_view()),
    path("users/<str:user_gid>", UserDetailView.as_view()),
    
]


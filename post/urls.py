from django.urls import path
from .views import (
    PostListView,
    PostCreateView,
    PostDetailView,
    CategoryListView,
    UserCreateView,
    UserListView,
    LoginView,
    RegisterUserView,
    
)

urlpatterns = [

      # Auth
    path("login/", LoginView.as_view(), name="login"),
    path("register/", RegisterUserView.as_view(), name="register"),

    # Users
    path("users/", UserListView.as_view()),
    path("users/register/", UserCreateView.as_view()),

    # Categories
    path("categories/", CategoryListView.as_view()),

    # Posts
    path("posts/", PostListView.as_view()),          # List + filter + search
    path("posts/create/", PostCreateView.as_view()),
    path("posts/<int:pk>/", PostDetailView.as_view()),
]
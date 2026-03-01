from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User

from .models import Post, Category
from .serializers import PostSerializer, CategorySerializer, UserSerializer
from .permissions import IsAuthorOrReadOnly


# ------------------------
# USER CRUD
# ------------------------

class UserCreateView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# ------------------------
# CATEGORY LIST
# ------------------------

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# ------------------------
# POST LIST (IMPORTANT)
# ------------------------

class PostListView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    # Filter by category, author, published_date
    filterset_fields = ["category", "author", "published_date"]

    # Search by title, content, author username
    search_fields = ["title", "content", "author__username"]

    # Sorting
    ordering_fields = ["published_date", "created_date", "category"]
    ordering = ["-created_date"]


# ------------------------
# CREATE POST
# ------------------------

class PostCreateView(generics.CreateAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


# ------------------------
# UPDATE / DELETE POST
# ------------------------

class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]
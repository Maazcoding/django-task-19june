from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Book
from .serializers import BookSerializer
from .permissions import IsOwnerOrReadOnly

class BookViewSet(viewsets.ModelViewSet):
    """
    Handles Listing, Retrieving, Creating, Updating, and Deleting Books.
    """
    serializer_class = BookSerializer
    
    # 1. Built-in and Custom Permission implementation
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_queryset(self):
        # 2. Optimized ORM Fetching to solve N+1 Problem
        # 'select_related' performs an SQL JOIN on Foreign Key (owner)
        # 'prefetch_related' issues a separate query for the Many-to-Many field (genres)
        queryset = Book.objects.select_related('owner').prefetch_related('genres').all()

        # 3. Custom Filter implementation via URL query parameters
        # Example URL usage: /api/books/?search_title=django
        title_query = self.request.query_params.get('search_title')
        if title_query is not None:
            queryset = queryset.filter(title__icontains=title_query)

        return queryset
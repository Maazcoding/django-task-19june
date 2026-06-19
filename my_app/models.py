from django.db import models
from django.contrib.auth.models import User

class AuthorProfile(models.Model):
   
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


class Book(models.Model):
  
    title = models.CharField(max_length=200)
    summary = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="books")

    def __str__(self):
        return self.title


class Genre(models.Model):
 
    name = models.CharField(max_length=100)
    books = models.ManyToManyField(Book, related_name="genres")

    def __str__(self):
        return self.name
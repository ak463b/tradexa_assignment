from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom user model.

    AbstractUser already provides:
        - username
        - first_name
        - last_name
        - email
        - password
    along with the rest of Django's standard auth fields
    (is_active, is_staff, date_joined, etc.).
    """

    def __str__(self):
        return self.username


class Post(models.Model):
    """
    A post created by an authenticated User.

    NOTE on the FK relationship:
    The `user` field below is a normal Django ForeignKey, so at the
    MODEL/ORM level Django fully understands and enforces the
    User <-> Post relationship (e.g. post.user, user.posts.all(),
    cascading deletes, etc.).

    However, db_constraint=False tells Django NOT to create an actual
    foreign key constraint in the database schema. This satisfies the
    assignment requirement: "Foreign key relationship exists between
    User and Post on Model level not on Database level."
    """

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
        db_constraint=False,
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}: {self.text[:50]}"

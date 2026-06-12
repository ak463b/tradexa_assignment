from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import PostForm, SignUpForm
from .models import Post


def signup_view(request):
    """Register a new user."""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('post_list')
    else:
        form = SignUpForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def post_list_view(request):
    """Show all posts (most recent first)."""
    posts = Post.objects.select_related('user').all()
    return render(request, 'accounts/post_list.html', {'posts': posts})


@login_required
def post_create_view(request):
    """
    Allow an authenticated user to create a new Post.
    The Post is automatically linked to request.user.
    """
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'accounts/post_form.html', {'form': form})

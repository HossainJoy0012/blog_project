from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PostForm
from .models import Post, Category
from django.shortcuts import render

@login_required
def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m() 
            messages.success(request, "Your blog post was created successfully!")
            return redirect("homepage")
    else:
        form = PostForm()
    return render(request, "add_post.html", {"form": form})


def all_posts(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "show_posts.html", {"posts": posts})

@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, "show_posts.html", {"posts": posts})

def categories(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def posts_by_categories(request):
    selected_categories = request.GET.getlist('categories')
    if selected_categories:
        selected_ids=[int(ids) for ids in selected_categories]
        for ids in selected_ids:
            posts=Post.objects.filter(categories=ids)
    else:
        posts=posts = Post.objects.all()

    posts=posts.order_by('-created_at')
    return render(request, "show_posts.html", {"posts": posts})

def posts_by_author(request,pk):
    posts = Post.objects.filter(author__pk=pk).order_by('-created_at')
    return render(request, "show_posts.html", {"posts": posts})

def post_details(request, pk):
    post = Post.objects.get(pk=pk)
    return render(request, 'post_details.html', {'post': post})

@login_required
def delete_post(request, pk):
    post = Post.objects.get(pk=pk)
    post.delete()
    return redirect("my_posts")
        
@login_required
def edit_post(request,pk):
    post = Post.objects.get(pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            edited_post = form.save(commit=False)
            edited_post.save()
            form.save_m2m() 
            messages.success(request, "Your blog post was successfully edited!")
            return redirect("post_details", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "edit_post.html", {"form": form, 'post': post})
from django.shortcuts import redirect, render, get_object_or_404
from blogs.models import Blog, Category
from django.contrib.auth.decorators import login_required
<<<<<<< HEAD
from .form import CategoryForm, BlogForm
=======
from .form import AddUserForm, CategoryForm, BlogForm, EditUserForm
from django.utils.text import slugify
from django.contrib.auth.models import User
>>>>>>> c4b8e3a (manage users functionality for managers)


@login_required(login_url='login')
def dashboard(request):
    categories_count = Category.objects.all().count()
    blogs_count = Blog.objects.filter(status='published').count()
    context ={
        'categories_count': categories_count,
        'blogs_count': blogs_count,
    }
    return render(request, 'dashboards/dashboard.html', context)


def categories(request):
    return render(request, 'dashboards/categories.html')

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories')
    form = CategoryForm
    context = {
        'form': form,
    }
    return render(request, 'dashboards/add_categories.html', context)

def edit_category(request,pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    form = CategoryForm(instance=category)
    context = {
        'form':form,
        'category':category,
    }
    return render(request, 'dashboards/edit_categories.html', context)

def delete_category(request,pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories')

def posts(request):
    posts = Blog.objects.all()
    context = {
        'posts':posts,
    }
    return render(request, 'dashboards/posts.html', context)

def add_post(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('posts')
    else:
        form = BlogForm()
    context = {
        'form':form
    }
    return render(request, 'dashboards/add_posts.html', context)
<<<<<<< HEAD
=======


def edit_post(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    if request.method == 'POST':
        form = BlogForm(request.POST,request.FILES, instance=post)
        if form.is_valid():
            form.save()
            title = form.cleaned_data['title']
            post.slug = slugify(title) + '-' + str(post.id)
            form.save()
            return redirect('posts')
    form = BlogForm(instance=post)
    context = {
        'form':form,
        'post':post,
    }
    return render(request, 'dashboards/edit_post.html', context)

def delete_post(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    post.delete()
    return redirect('posts')


def users(request):
    users = User.objects.all()
    context = {
        'users': users
    }
    return render(request, 'dashboards/users.html', context)

def add_user(request):
    if request.method == 'POST':
        form = AddUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users')
    form = AddUserForm()
    context = {
        'form':form
    }
    return render(request, 'dashboards/add_user.html', context)

def edit_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = EditUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('users')
    form = EditUserForm(instance=user)
    context = {
        'form': form,
        'user':user,
    }
    return render(request,'dashboards/edit_user.html',context)

def delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect('users')
>>>>>>> c4b8e3a (manage users functionality for managers)

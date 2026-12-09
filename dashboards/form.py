from django import forms
from blogs.models import Category, Blog
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
<<<<<<< HEAD
        fields = '__all__'
=======
        fields = ('title','category','featured_image','short_description','blog_body','status','is_featured')

class AddUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('first_name','last_name','username','email','is_active','is_staff','is_superuser','groups')

class EditUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','last_name','username','email','is_active','is_staff','is_superuser','groups')
        
>>>>>>> c4b8e3a (manage users functionality for managers)

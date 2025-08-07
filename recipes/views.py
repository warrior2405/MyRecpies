from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count
from .models import Recipe
from .forms import SignUpForm, RecipeForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

# @login_required
# def dashboard(request):
#     total_users = User.objects.count()
#     total_recipes = Recipe.objects.count()
#     user_recipes = Recipe.objects.filter(author=request.user).count()
#     recent_recipes = Recipe.objects.all()[:5]
    
#     context = {
#         'total_users': total_users,
#         'total_recipes': total_recipes,
#         'user_recipes': user_recipes,
#         'recent_recipes': recent_recipes,
#     }
#     return render(request, 'recipes/dashboard.html', context)
@login_required
def dashboard(request):
    recipe_name_q = request.GET.get('recipe_name_q', '')
    username_q = request.GET.get('username_q', '')

    total_users = User.objects.count()
    total_recipes = Recipe.objects.count()
    user_recipes = Recipe.objects.filter(author=request.user).count()

    recent_recipes = Recipe.objects.all()

    if recipe_name_q:
        recent_recipes = recent_recipes.filter(name__icontains=recipe_name_q)
    if username_q:
        recent_recipes = recent_recipes.filter(author__username__icontains=username_q)

    # Only show top 5 if no query
    # if not recipe_name_q and not username_q:
    #     recent_recipes = recent_recipes[:5]

    context = {
        'total_users': total_users,
        'total_recipes': total_recipes,
        'user_recipes': user_recipes,
        'recent_recipes': recent_recipes,
        'recipe_name_q': recipe_name_q,
        'username_q': username_q,
    }
    return render(request, 'recipes/dashboard.html', context)

@login_required
def add_recipe(request):
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.author = request.user
            recipe.save()
            messages.success(request, 'Recipe added successfully!')
            return redirect('my_recipes')
    else:
        form = RecipeForm()
    return render(request, 'recipes/add_recipe.html', {'form': form})

# @login_required
# def my_recipes(request):
#     if request.user.is_superuser:
#         recipes = Recipe.objects.all()
#     else:
#         recipes = Recipe.objects.filter(author=request.user)
#     return render(request, 'recipes/my_recipes.html', {'recipes': recipes})

@login_required
def my_recipes(request):
    if request.user.is_superuser:
        username_query = request.GET.get('username_q')
        recipe_query = request.GET.get('recipe_q')
        
        recipes = Recipe.objects.all()

        if username_query:
            recipes = recipes.filter(author__username__icontains=username_query)
        if recipe_query:
            recipes = recipes.filter(name__icontains=recipe_query)
    else:
        recipes = Recipe.objects.filter(author=request.user)

    return render(request, 'recipes/my_recipes.html', {
        'recipes': recipes
    })



@login_required
def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(request, 'recipes/recipe_detail.html', {'recipe': recipe})

@login_required
def edit_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    
    # Check permission
    if not request.user.is_superuser and recipe.author != request.user:
        messages.error(request, 'You can only edit your own recipes.')
        return redirect('my_recipes')
    
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            messages.success(request, 'Recipe updated successfully!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipes/edit_recipe.html', {'form': form, 'recipe': recipe})

@login_required
def delete_recipe(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    
    # Check permission
    if not request.user.is_superuser and recipe.author != request.user:
        messages.error(request, 'You can only delete your own recipes.')
        return redirect('my_recipes')
    
    if request.method == 'POST':
        recipe.delete()
        messages.success(request, 'Recipe deleted successfully!')
        return redirect('my_recipes')
    return render(request, 'recipes/recipe_detail.html', {'recipe': recipe})

@login_required
def my_account(request):
    user_recipes_count = Recipe.objects.filter(author=request.user).count()
    context = {
        'user': request.user,
        'recipes_count': user_recipes_count,
    }
    return render(request, 'recipes/my_account.html', context)
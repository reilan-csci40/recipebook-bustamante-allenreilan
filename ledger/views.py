from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Recipe, Profile
from .forms import RecipeForm, RecipeImageForm


def recipe_list(request):
    recipes = Recipe.objects.all()
    return render(
        request,
        "ledger/recipe_list.html",
        {
            "recipes": recipes,
            "page_title": "Recipe List",
        },
    )


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(
        request,
        "ledger/recipe_detail.html",
        {
            "recipe": recipe,
            "page_title": recipe.name,
        },
    )


@login_required
def recipe_add(request):
    if request.method == "POST":
        form = RecipeForm(request.POST)

        if form.is_valid():
            profile, created = Profile.objects.get_or_create(
                user=request.user,
                defaults={
                    "name": request.user.username,
                    "bio": "",
                    },
            )

            recipe = form.save(commit=False)
            recipe.author = profile
            recipe.save()
            return redirect(recipe.get_absolute_url())
    else:
        form = RecipeForm()

    return render(
        request,
        "ledger/recipe_add.html",
        {
            "form": form,
            "page_title": "Add Recipe",
        },
    )


@login_required
def add_image(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)

    if request.method == "POST":
        form = RecipeImageForm(request.POST, request.FILES)

        if form.is_valid():
            image = form.save(commit=False)
            image.recipe = recipe
            image.save()
            return redirect("recipe-detail", pk=recipe.pk)
    else:
        form = RecipeImageForm()

    return render(
        request,
        "ledger/add_image.html",
        {
            "form": form,
            "recipe": recipe,
            "page_title": f"Add Image to {recipe.name}",
        },
    )
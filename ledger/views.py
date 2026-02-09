from django.shortcuts import render
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

def recipe_list(request):
    return render(request, "ledger/recipe_list.html")

def recipe1(request):
    content = (DATA_DIR / "recipe_1.txt").read_text(encoding="utf-8")
    data = json.loads(content)

    return render(request, "ledger/recipe1.html", {
        "name": data["name"],
        "ingredients": data["ingredients"]
    })

def recipe2(request):
    content = (DATA_DIR / "recipe_2.txt").read_text(encoding="utf-8")
    data = json.loads(content)

    return render(request, "ledger/recipe2.html", {
        "name": data["name"],
        "ingredients": data["ingredients"]
    })

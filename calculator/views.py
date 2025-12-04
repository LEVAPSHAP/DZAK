from django.shortcuts import render

# База данных рецептов (как в условии)
DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 200,
        'сыр, г': 50,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'масло, г': 20,
    }
}

def recipe_view(request, recipe_name):
    # Получаем рецепт из базы данных
    if recipe_name not in DATA:
        return render(request, 'calculator/recipe.html', {
            'error': f'Рецепт "{recipe_name}" не найден'
        })

    # Получаем параметр servings из GET-запроса (по умолчанию — 1)
    servings_str = request.GET.get('servings')
    if servings_str and servings_str.isdigit() and int(servings_str) > 0:
        servings = int(servings_str)
    else:
        servings = 1

    # Рассчитываем количество ингредиентов на нужное число порций
    recipe = {
        ingredient: amount * servings
        for ingredient, amount in DATA[recipe_name].items()
    }

    # Формируем контекст для шаблона
    context = {
        'recipe_name': recipe_name,
        'servings': servings,
        'recipe': recipe
    }

    return render(request, 'calculator/recipe.html', context)

<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Рецепт: {{ recipe_name }}</title>
</head>
<body>
    <h1>Рецепт: {{ recipe_name }}</h1>

    {% if error %}
        <p style="color: red;">{{ error }}</p>
    {% else %}
        <p>Количество порций: {{ servings }}</p>
        <ul>
            {% for ingredient, amount in recipe.items %}
                <li>{{ ingredient }}: {{ amount }}</li>
            {% endfor %}
        </ul>
    {% endif %}

    <hr>
    <p><a href="/">Вернуться к списку рецептов</a></p>
</body>
</html>

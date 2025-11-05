def recipe_view(request, recipe_name):
    # Проверяем, существует ли рецепт
    if recipe_name not in DATA:
        # Если рецепт не найден, возвращаем пустой рецепт или можно добавить обработку ошибки
        recipe = {}
    else:
        # Копируем рецепт, чтобы не изменять оригинал
        recipe = DATA[recipe_name].copy()

    # Получаем параметр servings из GET-запроса, по умолчанию '1'
    servings_str = request.GET.get('servings', '1')

    # Конвертируем в int, если возможно и положительное
    try:
        servings = int(servings_str)
        if servings <= 0:
            servings = 1
    except ValueError:
        servings = 1

    # Умножаем количества на servings
    for ingredient in recipe:
        recipe[ingredient] *= servings

    # Формируем контекст
    context = {
        'recipe': recipe
    }

    # Рендерим шаблон
    return render(request, 'calculator/index.html', context)
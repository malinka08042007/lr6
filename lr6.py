def read_purchases(file_path):
    all_purchases = [] #складываем список покупок
    file = open(file_path, 'r', encoding='utf-8')  # ИСПРАВЛЕНО: используем file_path и encoding
    lines = file.readlines() #читаем все строки
    file.close()
    
    for line in lines:
        line = line.strip() #удаляем пробелы и переносы 
        if line == "":
            continue #если строка пустая, пропускаем ее и к следующей переходим 
        
        parts = line.split(';')
        if len(parts) != 5:
            continue 
        
        date = parts[0].strip()
        category = parts[1].strip()
        name = parts[2].strip()
        price_str = parts[3].strip()
        qty_str = parts[4].strip()
        
        if len(date) != 10:  
            continue
        if date[4] != '-' or date[7] != '-':  
            continue  # ДОБАВЛЕНО: пропускаем если дефисы не на местах
        
        try:
            price = float(price_str) #цена
            qty = float(qty_str) #количество
        except:
            continue 
        
        if price < 0 or qty < 0: 
            continue
        
        total = price * qty #общая стоимость
        purchase = {
            'date': date,
            'category': category,
            'name': name,
            'price': price,
            'qty': qty,
            'total': total
        }                 #словарь покупки 
        
        all_purchases.append(purchase) #Добавляем наш словарь purchase в список all_purchases
    
    return all_purchases  # ИСПРАВЛЕНО: ВНЕ цикла, возвращаем ВСЕ покупки


def count_errors(file_path):
    # Сначала считаем все строки
    file = open(file_path, 'r', encoding='utf-8')
    all_lines = file.readlines()
    file.close()
    
    # Потом считаем сколько строк прочиталось правильно
    good_purchases = read_purchases(file_path)
    
    # Ошибки = все строки минус правильные
    errors = len(all_lines) - len(good_purchases)
    return errors


def total_spent(purchases): #Считает сколько всего потратили.
    total = 0
    for p in purchases:
        total += p['total']
    return round(total, 2)  # Округляем до копеек


def spent_by_category(purchases): #Считает сколько потратили в каждой категории.
    categories = {}  # Словарь: категория сумма
    for p in purchases:
        cat = p['category']
        if cat in categories:
            categories[cat] += p['total']
        else:
            categories[cat] = p['total']
    
    # Округляем все суммы
    for cat in categories:
        categories[cat] = round(categories[cat], 2)
    
    return categories


def top_n_expensive(purchases, n=3): #Находит самые дорогие покупки.
    #Возвращает список из N самых дорогих покупок
    if not purchases:
        return []
    
    # Сортируем покупки по цене (дорогие вперед)
    # reverse=True значит от большего к меньшему
    sorted_purchases = sorted(purchases, key=lambda x: x['total'], reverse=True)
    
    # Берем первые n покупок
    return sorted_purchases[:n]


def write_report(purchases, errors, output_file):
    #Создает отчет и сохраняет в файл.
    file = open(output_file, 'w', encoding='utf-8')
    
    file.write("=" * 50 + "\n")  # Линия из 50 знаков "="
    file.write("ОТЧЕТ ПО АНАЛИЗУ ПОКУПОК\n")
    file.write("=" * 50 + "\n\n")
    
    file.write("1. ОБЩАЯ СТАТИСТИКА:\n")
    file.write("-" * 30 + "\n")  # Разделитель
    
    # Сколько валидных покупок
    file.write(f"Валидных покупок: {len(purchases)}\n")
    
    # Сколько ошибок в файле
    file.write(f"Ошибок в файле: {errors}\n")
    
    # Общая сумма
    total = total_spent(purchases)  # ИСПРАВЛЕНО: используем функцию
    file.write(f"Общая сумма всех покупок: {total:.2f}\n\n")
    
    file.write("2. РАСХОДЫ ПО КАТЕГОРИЯМ:\n")
    file.write("-" * 30 + "\n")
    
    # Считаем суммы по категориям
    categories = spent_by_category(purchases)  # ИСПРАВЛЕНО: используем функцию
    
    # Проверяем, есть ли данные
    if categories:
        sorted_cats = sorted(categories.items(), key=lambda x: x[1], reverse=True)
        for cat, summa in sorted_cats:
            file.write(f"{cat}: {summa:.2f}\n")  # Форматируем с 2 знаками после запятой
    else:
        file.write("Нет данных\n")
    
    file.write("\n") 
    
    file.write("3. ТОП-3 САМЫХ ДОРОГИХ ПОКУПОК:\n")
    file.write("-" * 30 + "\n")
    
    # Находим топ-3 покупки
    top3 = top_n_expensive(purchases, 3)  # ИСПРАВЛЕНО: используем функцию
    
    if top3:
        for i, p in enumerate(top3, 1): 
            file.write(f"{i}. {p['name']}\n")  # ИСПРАВЛЕНО: сначала номер и название
            file.write(f"   Категория: {p['category']}\n")  
            file.write(f"   Дата: {p['date']}\n")  # Дата покупки
            file.write(f"   Цена: {p['price']:.2f} x {p['qty']} = {p['total']:.2f}\n\n")  # Детали
    else:
        file.write("Нет данных\n")
    
    file.write("4. ВСЕ ВАЛИДНЫЕ ПОКУПКИ:\n")
    file.write("-" * 50 + "\n")
    
    if purchases:
        total_all = 0  # Для проверки суммы
        for i, p in enumerate(purchases, 1):  # i - номер покупки, начиная с 1
            file.write(f"Покупка #{i}:\n")
            file.write(f"  Дата: {p['date']}\n")
            file.write(f"  Категория: {p['category']}\n")
            file.write(f"  Название: {p['name']}\n")
            file.write(f"  Цена: {p['price']:.2f}\n")
            file.write(f"  Количество: {p['qty']}\n")
            file.write(f"  Сумма: {p['total']:.2f}\n")
            file.write("-" * 30 + "\n") 
            
            total_all += p['total']  
        
        file.write(f"\nИтоговая проверка: {total_all:.2f}\n")
    else:
        file.write("Нет валидных покупок\n")
    
    file.write("\n" + "=" * 50 + "\n")
    file.write("Отчет завершен\n")
    file.write("=" * 50 + "\n")
    
    file.close()
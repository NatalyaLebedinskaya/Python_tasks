# Создаём список
my_list = [11, 22, 33, 44, 33, "yes", 77,"no", 77,"yes", 9, 33]

# Уникальные элементы определяем через множество
unique_list = set(my_list)
unique_count = len(unique_list)
print(f"Уникальные элементы: {unique_list}\n"
      f"Количество уникальных элементов: {unique_count}\n")


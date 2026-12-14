from library import library

lib = library()

# Создаем отделы
lib.createDepartment(1, 'IT-отдел', 10)
lib.createDepartment(2, 'Бухгалтерия', 5)

# Создаем виды расходов
lib.createExpenseType(1, 'Канцтовары', 'Бумага, ручки', 5000)
lib.createExpenseType(2, 'Кофе', 'Для кухни', 2000)

# Создаем расходы
lib.createExpense(1, 'Бумага А4', 1, 1, 2000, '2023-10-05')
lib.createExpense(2, 'Кофе в зернах', 2, 2, 1500, '2023-10-12')

# Вывод данных
print('Список всех расходов:')
for e in lib.getExpenseList():
    print(e.getInfoStr())

print()
print('Отдел с кодом 1:', lib.getDepartment(1).getInfoStr())
print('Коды расходов:', lib.getExpenseCodes())

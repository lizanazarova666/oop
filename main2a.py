import sys
sys.path.append('../расходы1')

from library import library
from dataJSON import dataJSON

lib1 = library()
lib1.createDepartment(1, 'IT-отдел', 10)
lib1.createExpenseType(1, 'Канцтовары', 'Бумага, ручки', 5000)
lib1.createExpense(1, 'Бумага А4', 1, 1, 2000, '2023-10-05')

dat1 = dataJSON(lib1, 'old.json', 'new.json')
dat1.readFile('old.json')
dat1.writeFile('new.json')

# Вывод после чтения
print('Расходы после чтения из JSON:')
for e in lib1.getExpenseList():
    print(e.getInfoStr())

# Запись в новый файл
dat1.writeFile('new.json')
print('Файл new.json создан')

import os
from library import library
from dataSQL import dataSQL

lib1 = library()
lib1.createDepartment(1, 'IT-отдел', 10)
lib1.createExpenseType(1, 'Канцтовары', 'Бумага, ручки', 5000)
lib1.createExpense(1, 'Бумага А4', 1, 1, 2000, '2023-10-05')

lib2 = library()

dsql1 = dataSQL(lib1, 'old.sqlite', 'new.sqlite')
if os.path.isfile(dsql1.getOut()):
    os.remove(dsql1.getOut())

dsql1.write()

dsql2 = dataSQL(lib2, 'new.sqlite', 'new.sqlite')
dsql2.read()

print('Расходы после чтения из SQLite:')
for e in lib2.getExpenseList():
    print(e.getInfoStr())

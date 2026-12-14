from generalList import generalList
from expense import expense

class expenseList(generalList):
    def appendItem(self, value):
        if isinstance(value, expense):
            generalList.appendItem(self, value)

    def createItem(self, code, name, department=None, expenseType=None, amount=0, date=''):
        if code in self.getCodes():
            print('Расход с кодом %s уже существует' % (code,))
        else:
            e = expense(code, name, department, expenseType, amount, date)
            self.appendItem(e)
            return e

    def newItem(self, name, department=None, expenseType=None, amount=0, date=''):
        e = expense(self.getNewCode(), name, department, expenseType, amount, date)
        self.appendItem(e)
        return e

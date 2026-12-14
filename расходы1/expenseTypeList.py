from generalList import generalList
from expenseType import expenseType

class expenseTypeList(generalList):
    def appendItem(self, value):
        if isinstance(value, expenseType):
            generalList.appendItem(self, value)

    def createItem(self, code, name, description='', limit_val=0):
        if code in self.getCodes():
            print('Вид расхода с кодом %s уже существует' % (code,))
        else:
            e = expenseType(code, name, description, limit_val)
            self.appendItem(e)
            return e

    def newItem(self, name, description='', limit_val=0):
        e = expenseType(self.getNewCode(), name, description, limit_val)
        self.appendItem(e)
        return e

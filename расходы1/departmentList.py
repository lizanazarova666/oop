from generalList import generalList
from department import department

class departmentList(generalList):
    def appendItem(self, value):
        if isinstance(value, department):
            generalList.appendItem(self, value)

    def createItem(self, code, name, employee_count=0):
        if code in self.getCodes():
            print('Отдел с кодом %s уже существует' % (code,))
        else:
            d = department(code, name, employee_count)
            self.appendItem(d)
            return d

    def newItem(self, name, employee_count=0):
        d = department(self.getNewCode(), name, employee_count)
        self.appendItem(d)
        return d

    def getInfoStr(self):
        s = ''
        for i in self.getItems():
            s += i.getInfoStr() + ', '
        if s:
            s = s[:-2]
        return s

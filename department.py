from general import general

class department(general):
    def __init__(self, code=0, name='', employee_count=0):
        general.__init__(self, code, name)
        self.setEmployeeCount(employee_count)

    def setEmployeeCount(self, value):
        self.__employee_count = value

    def getEmployeeCount(self):
        return self.__employee_count

    def getInfoStr(self):
        s = self.getName()
        if self.getEmployeeCount():
            s += ' (сотрудников: %s)' % (self.getEmployeeCount(),)
        return s

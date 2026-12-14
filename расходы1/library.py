from departmentList import departmentList
from expenseTypeList import expenseTypeList
from expenseList import expenseList

class library:
    def __init__(self):
        self.__departmentList = departmentList()
        self.__expenseTypeList = expenseTypeList()
        self.__expenseList = expenseList()

    def clear(self):
        self.__departmentList.clear()
        self.__expenseTypeList.clear()
        self.__expenseList.clear()

    # --- Отделы ---
    def createDepartment(self, code, name, employee_count=0):
        return self.__departmentList.createItem(code, name, employee_count)

    def newDepartment(self, name, employee_count=0):
        return self.__departmentList.newItem(name, employee_count)

    def removeDepartment(self, code):
        self.__departmentList.removeItem(code)

    def getDepartment(self, code):
        return self.__departmentList.findByCode(code)

    def getDepartmentList(self):
        return self.__departmentList.getItems()

    def getDepartmentCodes(self):
        return self.__departmentList.getCodes()

    def getDepartmentNewCode(self):
        return self.__departmentList.getNewCode()

    # --- Виды расходов ---
    def createExpenseType(self, code, name, description='', limit_val=0):
        return self.__expenseTypeList.createItem(code, name, description, limit_val)

    def newExpenseType(self, name, description='', limit_val=0):
        return self.__expenseTypeList.newItem(name, description, limit_val)

    def removeExpenseType(self, code):
        self.__expenseTypeList.removeItem(code)

    def getExpenseType(self, code):
        return self.__expenseTypeList.findByCode(code)

    def getExpenseTypeList(self):
        return self.__expenseTypeList.getItems()

    def getExpenseTypeCodes(self):
        return self.__expenseTypeList.getCodes()

    # --- Расходы ---
    def createExpense(self, code, name, department_code, expenseType_code, amount, date=''):
        department = self.getDepartment(department_code)
        expenseType = self.getExpenseType(expenseType_code)
        if not department or not expenseType:
            print('Ошибка: Отдел или вид расхода не найдены')
            return
        e = self.__expenseList.createItem(code, name, department, expenseType, amount, date)
        return e

    def newExpense(self, name, department_code, expenseType_code, amount, date=''):
        department = self.getDepartment(department_code)
        expenseType = self.getExpenseType(expenseType_code)
        if not department or not expenseType:
            print('Ошибка: Отдел или вид расхода не найдены')
            return
        e = self.__expenseList.newItem(name, department, expenseType, amount, date)
        return e

    def removeExpense(self, code):
        self.__expenseList.removeItem(code)

    def getExpense(self, code):
        return self.__expenseList.findByCode(code)

    def getExpenseList(self):
        return self.__expenseList.getItems()

    def getExpenseCodes(self):
        return self.__expenseList.getCodes()

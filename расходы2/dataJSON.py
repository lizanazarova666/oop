import json
from data import data

class dataJSON(data):
    def read(self):
        with open(self.getInp(), 'r', encoding='utf-8') as f:
            data_json = json.load(f)

        for k in data_json.keys():
            if k == 'departments':
                for a in data_json[k]:
                    code, name, employee_count = 0, '', 0
                    for ak in a.keys():
                        if ak == 'code': code = a[ak]
                        if ak == 'name': name = a[ak]
                        if ak == 'employee_count': employee_count = a[ak]
                    self.getLib().createDepartment(code, name, employee_count)

            if k == 'expenseTypes':
                for a in data_json[k]:
                    code, name, description, limit_val = 0, '', '', 0
                    for ak in a.keys():
                        if ak == 'code': code = a[ak]
                        if ak == 'name': name = a[ak]
                        if ak == 'description': description = a[ak]
                        if ak == 'limit_val': limit_val = a[ak]
                    self.getLib().createExpenseType(code, name, description, limit_val)

            if k == 'expenses':
                for a in data_json[k]:
                    code, name, department_code, expenseType_code, amount, date = 0, '', 0, 0, 0, ''
                    for ak in a.keys():
                        if ak == 'code': code = a[ak]
                        if ak == 'name': name = a[ak]
                        if ak == 'department_code': department_code = a[ak]
                        if ak == 'expenseType_code': expenseType_code = a[ak]
                        if ak == 'amount': amount = a[ak]
                        if ak == 'date': date = a[ak]
                    self.getLib().createExpense(code, name, department_code, expenseType_code, amount, date)

    def write(self):
        data = {'departments': [], 'expenseTypes': [], 'expenses': []}

        for d in self.getLib().getDepartmentList():
            dd = {}
            dd['code'] = d.getCode()
            dd['name'] = d.getName()
            dd['employee_count'] = d.getEmployeeCount()
            data['departments'].append(dd)

        for t in self.getLib().getExpenseTypeList():
            td = {}
            td['code'] = t.getCode()
            td['name'] = t.getName()
            td['description'] = t.getDescription()
            td['limit_val'] = t.getLimitVal()
            data['expenseTypes'].append(td)

        for e in self.getLib().getExpenseList():
            ed = {}
            ed['code'] = e.getCode()
            ed['name'] = e.getName()
            ed['department_code'] = e.getDepartmentCode()
            ed['expenseType_code'] = e.getExpenseTypeCode()
            ed['amount'] = e.getAmount()
            ed['date'] = e.getDate()
            data['expenses'].append(ed)

        with open(self.getOut(), 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

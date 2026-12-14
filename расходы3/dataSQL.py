import sqlite3 as db
from data import data

class dataSQL(data):
    def read(self):
        conn = db.connect(self.getInp())
        curs = conn.cursor()

        curs.execute('select code, name, employee_count from departments')
        data = curs.fetchall()
        for r in data:
            self.getLib().createDepartment(r[0], r[1], r[2])

        curs.execute('select code, name, description, limit_val from expense_types')
        data = curs.fetchall()
        for r in data:
            self.getLib().createExpenseType(r[0], r[1], r[2], r[3])

        curs.execute('select code, name, department_code, expenseType_code, amount, date from expenses')
        data = curs.fetchall()
        for r in data:
            self.getLib().createExpense(r[0], r[1], r[2], r[3], r[4], r[5])

        conn.close()

    def write(self):
        conn = db.connect(self.getOut())
        curs = conn.cursor()

        curs.executescript('''
        PRAGMA foreign_keys = ON;

        create table if not exists departments
        (code integer primary key,
         name text,
         employee_count integer);

        create table if not exists expense_types
        (code integer primary key,
         name text,
         description text,
         limit_val integer);

        create table if not exists expenses
        (code integer primary key,
         name text,
         department_code integer references departments(code) on update cascade on delete cascade,
         expenseType_code integer references expense_types(code) on update cascade on delete cascade,
         amount integer,
         date text);
        ''')

        for d in self.getLib().getDepartmentList():
            curs.execute("insert into departments(code, name, employee_count) values(?, ?, ?)",
                         (d.getCode(), d.getName(), d.getEmployeeCount()))

        for t in self.getLib().getExpenseTypeList():
            curs.execute("insert into expense_types(code, name, description, limit_val) values(?, ?, ?, ?)",
                         (t.getCode(), t.getName(), t.getDescription(), t.getLimitVal()))

        for e in self.getLib().getExpenseList():
            curs.execute("insert into expenses(code, name, department_code, expenseType_code, amount, date) values(?, ?, ?, ?, ?, ?)",
                         (e.getCode(), e.getName(), e.getDepartmentCode(), e.getExpenseTypeCode(), e.getAmount(), e.getDate()))

        conn.commit()
        conn.close()

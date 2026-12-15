from general import general

class expenseType(general):
    def __init__(self, code=0, name='', description='', limit_val=0):
        general.__init__(self, code, name)
        self.setDescription(description)
        self.setLimitVal(limit_val)

    def setDescription(self, value):
        self.__description = value

    def setLimitVal(self, value):
        self.__limit_val = value

    def getDescription(self):
        return self.__description

    def getLimitVal(self):
        return self.__limit_val

    def getInfoStr(self):
        s = self.getName()
        if self.getLimitVal():
            s += ' (лимит: %s)' % (self.getLimitVal(),)
        return s

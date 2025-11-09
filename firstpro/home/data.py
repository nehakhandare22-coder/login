class Emp:
    eid:int
    name:str
    sal:float
    def __init__(self,eid,name,sal):
        self.eid=eid
        self.name=name
        self.sal=sal
    def __str__(self):
        return str(self.eid)+' '+self.name+' '+str(self.sal)
e1=Emp(101,'ajay',25000)
e2=Emp(102,'jay',28000)
e3=Emp(103,'jaya',35000)
e=[e1,e2,e3]
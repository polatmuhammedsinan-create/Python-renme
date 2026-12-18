from datetime import datetime
# from datetime import date
# from datetime import time

# import datetime



simdi = datetime.now()

result = simdi.date()
result = simdi.year
result = simdi.hour
result = simdi.fold

result = datetime.ctime(simdi)
result = datetime.strftime(simdi,'%Y')
result = datetime.strftime(simdi,'%y')
result = datetime.strftime(simdi,'%X')
result = datetime.strftime(simdi,'%x')
result = datetime.strftime(simdi,'%D')
result = datetime.strftime(simdi,'%d')
result = datetime.strftime(simdi,'%B')
result = datetime.strftime(simdi,'%b')
result = datetime.strftime(simdi,'%A')
result = datetime.strftime(simdi,'%a')
result = datetime.strftime(simdi,'%W')
result = datetime.strftime(simdi,'%w')




t = '21 Nisan 2019 hour 10:12:30'
result = datetime.strftime(t,'%d %B %Y hour %H:%M:%S')












print(result)
# print(datetime.now())
# print(datetime.now().time)


#calendar module

'''import calendar
year=2007
month=7
print(calendar.month(year,month))'''

#whole year
'''year=2007
print(calendar.calendar(year))'''

#runtime values
'''import calendar
year=int(input("Year "))
month=int(input("Month "))
print(calendar.month(year,month))'''

#datetime
#date

'''from datetime import date
a=date.today()
print(a)'''

#time and date
'''import datetime
a=datetime.datetime.now()
print(a)'''

#time
import time
a=time.time()
print(a)#epoch time output

#coverting the epoch time into local time
b=time.localtime(a)
#print(b)
print(f"Today Date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"Time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")

















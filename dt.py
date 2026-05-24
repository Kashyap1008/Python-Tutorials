import datetime

d=datetime.date(2026,7,24)

print(d)


tday=datetime.date.today()
print(tday)

print(tday.weekday())
print(tday.isoweekday())



tdelta =datetime.timedelta(days = 7)
print(tday +tdelta)
print(tday- tdelta)


print(tdelta)


bday=datetime.date(2026,8,10)
till_bday =bday -tday
print(till_bday.total_seconds())

t =datetime.time(9,30,45,100000)

print(t.minute)

dt = datetime.datetime(2026,8,10,6,45,35,100000)
print(dt)


tdelta =datetime.timedelta(hours=7)
print(dt + tdelta)

dt = datetime.datetime.today()
dt_now=datetime.datetime.now()
dt_utcnow =datetime.datetime.utcnow()

print( dt )
print(dt_now)
print(dt_utcnow)



import pytz
dt = datetime.datetime(2026,7,27,12,30,45,tzinfo=pytz.UTC)

print(dt)
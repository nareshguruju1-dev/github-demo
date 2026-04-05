import datetime

current_date=datetime.datetime.now()
current_time=datetime.datetime.today().time()
current_today=datetime.datetime.today()

print(current_date)
print(current_time)
print(current_today)

filename=current_today.strftime('%Y-%M-%D-%H-%M-%S')

print(filename)
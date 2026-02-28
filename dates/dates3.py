import datetime
now = datetime.datetime.now()
new_time = datetime.datetime(
    now.year,
    now.month,
    now.day,
    now.hour,
    now.minute,
    now.second
)
print( new_time)
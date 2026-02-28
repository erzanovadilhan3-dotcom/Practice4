import datetime
today = datetime.date.today()
five_days = datetime.timedelta(days=5)
result = today - five_days
print( result)
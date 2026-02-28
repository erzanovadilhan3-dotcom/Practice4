import datetime
today = datetime.date.today()
print("Вчера:", today - datetime.timedelta(days=1))
print("Сегодня:", today)
print("Завтра:", today + datetime.timedelta(days=1))
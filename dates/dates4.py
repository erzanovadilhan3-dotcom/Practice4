import datetime

date1 = datetime.datetime(2025, 3, 15, 12, 0, 0)
date2 = datetime.datetime(2025, 3, 17, 15, 30, 0)
difference = date2 - date1
days = difference.days
seconds = difference.seconds
total_seconds = days * 24 * 60 * 60 + seconds
print("Всего секунд:", total_seconds)
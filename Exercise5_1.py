#Exercise 5.1
import time
stamp = time.time()
# 60 seconds in a minute, 60 minutes in an hour, 24 hours in a day
day = 60 * 60 * 24
# days since the epoch
daysSince = int(stamp // day)
# seconds in current day
currentSeconds = int(stamp % day)
# hours in current day by Greenwich Mean Time
hour = currentSeconds // (60 * 60)
# minutes in current day by Greenwich Mean Time
minute = (currentSeconds - (hour * 60 * 60)) // 60
# seconds in current day by Greenwich Mean Time
second = currentSeconds - (hour * 60**2) - (minute * 60)

print(f"It has been {daysSince} days since the epoch")
print(f"the current time in GMT military time is {hour} : {minute} : {second}")

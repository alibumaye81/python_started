print("The boy is running")
import time
print(time.ctime(0))
print(time.ctime(1000000000))
print(time.time())
print(time.ctime(time.time()))
time_obj = time.localtime()
print(time_obj)
local_time= time.strftime("%A, %B %d %Y %H:%M:%S", time_obj)
print(local_time)
time_str = "Thursday, June 14 2018 12:00:00"
time_obj = time.strptime(time_str, "%A, %B %d %Y %H:%M:%S")



from datetime import datetime
import time

# Get current local time

current_time = time.localtime()

# Format the time as required

formatted_time = time.strftime("%a %b %d %H:%M:%S %Z %Y", current_time)
print("Current Date and Time:", formatted_time) 

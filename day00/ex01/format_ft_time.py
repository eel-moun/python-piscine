from datetime import datetime
import time

t = time.time()

date = datetime.now()
dateformat = f"Seconds since January 1, 1970: {t:,.4f} or {t: .2e} in scientific notation"
stringformat = date.strftime("%b %d %Y")
print(dateformat)
print(stringformat)
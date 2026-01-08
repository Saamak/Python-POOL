import time
import datetime

timestamp = time.time()
print(f"Seconds since January 1, 1970: {timestamp:,.4f} or {timestamp:.2e} in scientific notation")
print(time.strftime("%b %d %Y", time.localtime(timestamp)))

# notation scientifique avec 2 décimales
# {timestamp:,.4f} or {timestamp:.2e}
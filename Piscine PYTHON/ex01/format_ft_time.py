import time
from datetime import datetime
seconds = time.time()

line = f"Seconds since January, {seconds:,.4f} or {seconds:,.2e} in scientific notation"
print(line)
print(datetime.now().strftime("%b %d %Y"))







#>python format_ft_time.py | cat -e
#Seconds since January 1, 1970: 1,666,355,857.3622 or 1.67e+09 in scientific notation$
#Oct 21 2022$
#$>
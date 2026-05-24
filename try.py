

import csv
try:
    f =open('new_pt.csv')
    h = b

except FileNotFoundError:
    print('soory ,we could not open this')
except Exception:
    print('oops,something went wrong')
finally:
    print('no matter what it is executed')
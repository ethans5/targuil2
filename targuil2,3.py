from datetime import datetime, timedelta
def gen_date(date,num1,num2):
    date1=datetime.strptime(date,"%Y-%m-%d").date()
    return list(map(lambda x: (date1 + timedelta(days=x*num2)).isoformat(), range(num1)))

from convertdate import hebrew
def gen_hebrew(date,num1,num2):
    date1=datetime.strptime(date,"%Y-%m-%d").date()
    return list(map(lambda x: hebrew.from_gregorian(*(date1 + timedelta(days=x*num2)).timetuple()[:3]), range(num1)))
print(gen_hebrew("2025-09-08", 6, 3))
print(gen_date("2025-09-08", 6, 3))
from datetime import datetime,date , timedelta

from core.constants.variables import BASE_YEAR, MONTH_YEAR, DAY_YEAR

def format(date_arg,format_string = "%Y%m%d"):
        return date_arg.strftime(format_string)

def now(format_string = "%Y-%m-%d"):
        today = date.today()
        return format(today,format_string)

def base_date_format(format_string = "%Y%m%d"):
        return format(base_date(),format_string)

def base_date():
        return date(BASE_YEAR,MONTH_YEAR,DAY_YEAR)

def add_delta_time(**kwargs):
        return timedelta(**kwargs)

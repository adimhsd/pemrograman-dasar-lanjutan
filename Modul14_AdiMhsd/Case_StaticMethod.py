class DateUtils:
    @staticmethod
    def is_leap_year(year):
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    
    @staticmethod
    def get_days_in_month(year, month):
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if month == 2 and DateUtils.is_leap_year(year):
            return 29
        return days_in_month[month - 1]

# Penggunaan
print(DateUtils.is_leap_year(2020))  # Output: True
print(DateUtils.get_days_in_month(2020, 2))  # Output: 29

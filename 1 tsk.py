from datetime import datetime
from typing import Optional, Tuple


class Date:
    """Class for working with dates in 'dd.mm.yyyy' format."""
    
    def __init__(self, date_str: str) -> None:
        """
        Initialize a Date object.
        
        Args:
            date_str: Date string in 'dd.mm.yyyy' format
        """
        self._date: Optional[Tuple[int, int, int]] = None
        self.date = date_str
    
    @property
    def date(self) -> Optional[str]:
        """
        Get formatted date string.
        
        Returns:
            Formatted date string like 'd mmm yyyy г.' or None if invalid
        """
        if self._date is None:
            return None
        
        day, month, year = self._date
        month_names: dict = {
            1: 'jan', 2: 'feb', 3: 'mar', 4: 'apr',
            5: 'may', 6: 'jun', 7: 'jul', 8: 'aug',
            9: 'sep', 10: 'oct', 11: 'nov', 12: 'dec'
        }
        
        return f"{int(day)} {month_names[month]} {year}"
    
    @date.setter
    def date(self, value: str) -> None:
        """
        Set date with validation.
        
        Args:
            value: Date string in 'dd.mm.yyyy' format
        
        Returns:
            None
        """
        try:
            parts = value.split('.')
            if len(parts) != 3:
                raise ValueError
            
            day: int = int(parts[0])
            month: int = int(parts[1])
            year: int = int(parts[2])
            
            if not (1 <= year <= 9999):
                raise ValueError
            
            if not (1 <= month <= 12):
                raise ValueError
            
            days_in_month: list = [31, 28, 31, 30, 31, 30,
                                   31, 31, 30, 31, 30, 31]
            
            is_leap: bool = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
            if month == 2 and is_leap:
                days_in_month[1] = 29
            
            if not (1 <= day <= days_in_month[month - 1]):
                raise ValueError
            
            self._date = (day, month, year)
            
        except (ValueError, IndexError):
            print("error")
            self._date = None
    
    def to_timestamp(self) -> Optional[int]:
        """
        Convert date to Unix timestamp.
        
        Returns:
            Number of seconds since 01.01.1970, or None if date is invalid
        """
        if self._date is None:
            return None
        
        day, month, year = self._date
        dt: datetime = datetime(year, month, day)
        return int(dt.timestamp())
    
    def _to_datetime(self) -> Optional[datetime]:
        """
        Convert to datetime object.
        
        Returns:
            datetime object or None if date is invalid
        """
        if self._date is None:
            return None
        day, month, year = self._date
        return datetime(year, month, day)
    
    def __lt__(self, other: 'Date') -> bool:
        """
        Less than operator (<).
        
        Args:
            other: Another Date object to compare with
        
        Returns:
            True if current date is less than other, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return False
        return self._to_datetime() < other._to_datetime()
    
    def __le__(self, other: 'Date') -> bool:
        """
        Less than or equal operator (<=).
        
        Args:
            other: Another Date object to compare with
        
        Returns:
            True if current date is less than or equal to other, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return False
        return self._to_datetime() <= other._to_datetime()
    
    def __gt__(self, other: 'Date') -> bool:
        """
        Greater than operator (>).
        
        Args:
            other: Another Date object to compare with
        
        Returns:
            True if current date is greater than other, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return False
        return self._to_datetime() > other._to_datetime()
    
    def __ge__(self, other: 'Date') -> bool:
        """
        Greater than or equal operator (>=).
        
        Args:
            other: Another Date object to compare with
        
        Returns:
            True if current date is greater than or equal to other, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return False
        return self._to_datetime() >= other._to_datetime()
    
    def __eq__(self, other: object) -> bool:
        """
        Equal operator (==).
        
        Args:
            other: Another object to compare with
        
        Returns:
            True if dates are equal, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return False
        return self._to_datetime() == other._to_datetime()
    
    def __ne__(self, other: object) -> bool:
        """
        Not equal operator (!=).
        
        Args:
            other: Another object to compare with
        
        Returns:
            True if dates are not equal, False otherwise
        """
        if not isinstance(other, Date) or self._date is None or other._date is None:
            return True
        return self._to_datetime() != other._to_datetime()
    
    def __str__(self) -> str:
        """
        String representation for print().
        
        Returns:
            Formatted date string or 'None'
        """
        if self._date is None:
            return "None"
        result = self.date
        return result if result is not None else "None"


if __name__ == "__main__":
    d1 = Date('07.12.2021')
    print(d1.date)
    
    d1.date = '14.02.2022'
    print(d1.date)
    
    print(d1.to_timestamp())
    
    d2 = Date('32.14.2020')
    print(d2.date)
    
    d2.date = '29.02.2021'
    print(d2)
    
    d2.date = '29.02.2020'
    print(d2.date)
    
    if d1 < d2:
        print('YES')
    else:
        print('NO')
    
    print(d1 >= d2)
    print(d1 != Date('01.01.2023'))
    print(d1 <= d2)
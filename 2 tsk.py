from datetime import datetime
from typing import List, Optional


class AirTicket:
    """Class representing an airline ticket."""
    
    def __init__(self, passenger_name: str, _from: str, to: str, date_time: str,
                 flight: str, seat: str, _class: str, gate: str) -> None:
        """
        Initialize an AirTicket object.
        
        Args:
            passenger_name: Name of the passenger
            _from: Departure airport code
            to: Arrival airport code
            date_time: Date and time of flight (MM/DD/YYYY HH:MM)
            flight: Flight number
            seat: Seat number
            _class: Ticket class (P - Premium, S - Standard, C - Economy)
            gate: Gate number
        """
        self.passenger_name: str = passenger_name
        self._from: str = _from
        self.to: str = to
        self.date_time: str = date_time
        self.flight: str = flight
        self.seat: str = seat
        self._class: str = _class
        self.gate: str = gate
    
    def __str__(self) -> str:
        """
        Return string representation of the ticket for table display.
        
        Returns:
            Formatted string with ticket data aligned in table columns
        """
        return (f"|{self.passenger_name:^16}|"
                f"{self._from:^4}|"
                f"{self.to:^3}|"
                f"{self.date_time:^17}|"
                f"{self.flight:^22}|"
                f"{self.seat:^5}|"
                f"{self._class:^4}|"
                f"{self.gate:^5}|")


class Load:
    """Class for loading ticket data from a file."""
    
    data: List[AirTicket] = []
    
    @classmethod
    def write(cls, filename: str) -> List[AirTicket]:
        """
        Load ticket data from file and create AirTicket objects.
        
        Args:
            filename: Name of the file to read from
        
        Returns:
            List of AirTicket objects created from file data
        """
        cls.data = []
        
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines: List[str] = file.readlines()
                
                if not lines:
                    return cls.data
                
                headers: List[str] = lines[0].strip().split(';')
                headers = [h.strip() for h in headers if h.strip()]
                
                for line in lines[1:]:
                    line = line.strip()
                    if not line:
                        continue
                    
                    values: List[str] = line.split(';')
                    values = [v.strip() for v in values if v.strip() or v == '']
                    
                    if len(values) >= 8:
                        ticket: AirTicket = AirTicket(
                            passenger_name=values[0],
                            _from=values[1],
                            to=values[2],
                            date_time=values[3],
                            flight=values[4],
                            seat=values[5],
                            _class=values[6],
                            gate=values[7]
                        )
                        cls.data.append(ticket)
        
        except FileNotFoundError:
            print(f"File {filename} not found")
        except Exception as e:
            print(f"Error reading file: {e}")
        
        return cls.data


if __name__ == "__main__":
    tickets: List[AirTicket] = Load.write('tickets.txt')
    print('-' * 79)
    print('|     NAME       |FROM|TO |   DATE/TIME    |       FLIGHT       |SEAT|CLS|GATE|')
    print('=' * 79)
    for item in Load.data:
        print(item)
    print('-' * 79)
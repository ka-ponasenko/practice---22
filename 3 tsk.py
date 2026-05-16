from typing import List, Dict


class Date:
    """Simple class for working with dates."""
    
    def __init__(self, date_str: str) -> None:
        """
        Initialize a Date object.
        
        Args:
            date_str: Date string in format 'dd.mm.yyyy'
        
        Returns:
            None
        """
        self.date_str: str = date_str


class User:
    """Class representing an employee."""
    
    def __init__(self, user_id: str, nick_name: str, first_name: str,
                 last_name: str, middle_name: str, gender: str) -> None:
        """
        Initialize a User object.
        
        Args:
            user_id: Unique identifier for the user
            nick_name: Nickname of the user
            first_name: First name of the user
            last_name: Last name of the user
            middle_name: Middle name of the user
            gender: Gender of the user (M/F)
        
        Returns:
            None
        """
        self.id: str = user_id
        self.nick_name: str = nick_name
        self.first_name: str = first_name
        self.last_name: str = last_name
        self.middle_name: str = middle_name
        self.gender: str = gender
    
    def __str__(self) -> str:
        """
        Return string representation of user.
        
        Returns:
            Formatted string like 'FirstName LastName (nickname)'
        """
        if self.last_name:
            return f"{self.first_name} {self.last_name} ({self.nick_name})"
        return f"{self.first_name} ({self.nick_name})"


class Meeting:
    """Class representing work meetings."""
    
    lst_meeting: List['Meeting'] = []
    
    def __init__(self, meeting_id: str, date: str, title: str) -> None:
        """
        Initialize a Meeting object.
        
        Args:
            meeting_id: Unique identifier for the meeting
            date: Date of the meeting in format 'dd.mm.yyyy'
            title: Title of the meeting
        
        Returns:
            None
        """
        self.id: str = meeting_id
        self.date: str = date
        self.title: str = title
        self.employees: List[User] = []
    
    def add_person(self, person: User) -> None:
        """
        Add a person to the meeting.
        
        Args:
            person: User object to add to the meeting
        
        Returns:
            None
        """
        self.employees.append(person)
    
    def count(self) -> int:
        """
        Count number of employees in the meeting.
        
        Returns:
            Number of employees in the meeting
        """
        return len(self.employees)
    
    @classmethod
    def count_meeting(cls, date: Date) -> int:
        """
        Count meetings on specific date.
        
        Args:
            date: Date object to check
        
        Returns:
            Number of meetings scheduled on that date
        """
        count: int = 0
        for meeting in cls.lst_meeting:
            if meeting.date == date.date_str:
                count += 1
        return count
    
    @classmethod
    def total(cls) -> int:
        """
        Return total number of meetings.
        
        Returns:
            Total number of meetings in lst_meeting
        """
        return len(cls.lst_meeting)
    
    def __str__(self) -> str:
        """
        Return string representation of meeting.
        
        Returns:
            Formatted string like 'id date title [employee1, employee2, ...]'
        """
        employees_str: str = ", ".join([str(emp) for emp in self.employees])
        return f"{self.id} {self.date} {self.title} [{employees_str}]"


class Load:
    """Class for loading data from files."""
    
    @classmethod
    def write(cls, meetings_file: str, persons_file: str, pers_meetings_file: str) -> None:
        """
        Load data from files and create objects.
        
        Args:
            meetings_file: Path to file containing meeting data
            persons_file: Path to file containing person data
            pers_meetings_file: Path to file containing person-meeting relations
        
        Returns:
            None
        """
        users: Dict[str, User] = {}
        
        with open(persons_file, 'r', encoding='utf-8') as f:
            lines: List[str] = f.readlines()
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                parts: List[str] = line.split(';')
                if len(parts) >= 6:
                    user: User = User(
                        parts[0], parts[1], parts[2],
                        parts[3], parts[4], parts[5]
                    )
                    users[user.id] = user
        
        with open(meetings_file, 'r', encoding='utf-8') as f:
            lines: List[str] = f.readlines()
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                parts: List[str] = line.split(';')
                if len(parts) >= 3:
                    meeting: Meeting = Meeting(parts[0], parts[1], parts[2])
                    Meeting.lst_meeting.append(meeting)
        
        with open(pers_meetings_file, 'r', encoding='utf-8') as f:
            lines: List[str] = f.readlines()
            for line in lines[1:]:
                line = line.strip()
                if not line:
                    continue
                parts: List[str] = line.split(';')
                if len(parts) >= 2:
                    meet_id: str = parts[0]
                    user_id: str = parts[1]
                    for meeting in Meeting.lst_meeting:
                        if meeting.id == meet_id and user_id in users:
                            meeting.add_person(users[user_id])



def main() -> None:
    """Main function to run the program."""
    Load.write('meetings.txt', 'persons.txt', 'pers_meetings.txt')
    
    for item in Meeting.lst_meeting:
        print(item)
    
    print(Meeting.total())
    print(Meeting.count_meeting(Date('21.04.2020')))


if __name__ == "__main__":
    main()
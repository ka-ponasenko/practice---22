import math
from typing import Any, List


class GeometricObject:
    """Base class for geometric objects."""
    
    def __init__(self, x: float = 0.0, y: float = 0.0, 
                 color: str = 'black', filled: bool = False) -> None:
        """
        Initialize a GeometricObject.
        
        Args:
            x: X coordinate (default 0.0)
            y: Y coordinate (default 0.0)
            color: Color of the object (default 'black')
            filled: Fill status (default False)
        """
        self._x: float = x
        self._y: float = y
        self.color: str = color
        self.filled: bool = filled
    
    def set_coordinate(self, x: float, y: float) -> None:
        """
        Set x and y coordinates.
        
        Args:
            x: New X coordinate
            y: New Y coordinate
        """
        self._x = x
        self._y = y
    
    def set_color(self, color: str) -> None:
        """
        Set color of the object.
        
        Args:
            color: New color
        """
        self.color = color
    
    def set_filled(self, filled: bool) -> None:
        """
        Set fill status.
        
        Args:
            filled: New fill status (True/False)
        """
        self.filled = filled
    
    def get_x(self) -> float:
        """Return X coordinate."""
        return self._x
    
    def get_y(self) -> float:
        """Return Y coordinate."""
        return self._y
    
    def get_color(self) -> str:
        """Return color."""
        return self.color
    
    def is_filled(self) -> bool:
        """Return fill status."""
        return self.filled
    
    def __str__(self) -> str:
        """Return string representation."""
        return f"({self._x}, {self._y})\ncolor: {self.color}\nfilled: {self.filled}"
    
    def __repr__(self) -> str:
        """Return representation for debugging."""
        return f"({self._x}, {self._y}) {self.color} {'filled' if self.filled else 'no filled'}"


class Rectangle(GeometricObject):
    """Class representing a rectangle."""
    
    def __init__(self, x: float = 0.0, y: float = 0.0, 
                 width: float = 0.0, height: float = 0.0,
                 color: str = 'black', filled: bool = False) -> None:
        """
        Initialize a Rectangle.
        
        Args:
            x: X coordinate
            y: Y coordinate
            width: Width of rectangle
            height: Height of rectangle
            color: Color of rectangle
            filled: Fill status
        """
        super().__init__(x, y, color, filled)
        self.width: float = width
        self.height: float = height
    
    def set_width(self, width: float) -> None:
        """Set width of rectangle."""
        self.width = width if width >= 0 else 0.0
    
    def set_height(self, height: float) -> None:
        """Set height of rectangle."""
        self.height = height if height >= 0 else 0.0
    
    def get_width(self) -> float:
        """Return width of rectangle."""
        return self.width
    
    def get_height(self) -> float:
        """Return height of rectangle."""
        return self.height
    
    def get_area(self) -> float:
        """Calculate and return area of rectangle."""
        return self.width * self.height
    
    def get_perimetr(self) -> float:
        """Calculate and return perimeter of rectangle."""
        return 2 * (self.width + self.height)
    
    def __str__(self) -> str:
        """Return string representation."""
        return (f"width: {self.width}\nheight: {self.height}\n"
                f"({self._x}, {self._y})\ncolor: {self.color}\nfilled: {self.filled}")
    
    def __repr__(self) -> str:
        """Return representation for debugging."""
        return (f"width: {self.width} height: {self.height} "
                f"({self._x}, {self._y}) {self.color} "
                f"{'filled' if self.filled else 'no filled'}")


class Circle(GeometricObject):
    """Class representing a circle."""
    
    def __init__(self, x: float = 0.0, y: float = 0.0, 
                 radius: float = 0.0, color: str = 'black', 
                 filled: bool = False) -> None:
        """
        Initialize a Circle.
        
        Args:
            x: X coordinate
            y: Y coordinate
            radius: Radius of circle
            color: Color of circle
            filled: Fill status
        """
        super().__init__(x, y, color, filled)
        self._radius: float = radius if radius >= 0 else 0.0
    
    @property
    def radius(self) -> float:
        """Get radius of circle."""
        return self._radius
    
    @radius.setter
    def radius(self, value: float) -> None:
        """Set radius of circle."""
        self._radius = value if value >= 0 else 0.0
    
    def get_area(self) -> float:
        """Calculate and return area of circle."""
        return math.pi * self.radius ** 2
    
    def get_perimetr(self) -> float:
        """Calculate and return circumference of circle."""
        return 2 * math.pi * self.radius
    
    def get_diametr(self) -> float:
        """Calculate and return diameter of circle."""
        return 2 * self.radius
    
    def __str__(self) -> str:
        """Return string representation."""
        return (f"radius: {self.radius}\n({self._x}, {self._y})\n"
                f"color: {self.color}\nfilled: {self.filled}")
    
    def __repr__(self) -> str:
        """Return representation for debugging."""
        return (f"radius: {self.radius} ({self._x}, {self._y}) "
                f"{self.color} {'filled' if self.filled else 'no filled'}")


def main() -> None:
    """Main function to test all classes."""
    point = GeometricObject()
    print(point)
    print()
    
    point.set_coordinate(-4, 9)
    print(point.get_x())
    print(point.get_y())
    point.set_color('red')
    print(point.get_color())
    point.set_filled(True)
    print(point.is_filled())
    print()
    
    print(point)
    print()
    
    point_2 = GeometricObject(8, -4, 'blue', True)
    print(point_2)
    print()
    
    circle = Circle()
    print(circle)
    print()
    
    circle.radius = -34
    print(circle.radius)
    circle.radius = 12
    print(circle.radius)
    print()
    
    circle_2 = Circle(3, -100, 20, 'green', True)
    print(circle_2)
    print()
    
    circle_2.set_color('grey')
    print(circle_2.get_color())
    print()
    
    print(circle_2.get_area())
    print(circle_2.get_perimetr())
    print(circle_2.get_diametr())
    print()
    
    circle_3 = Circle(90, -84, -223, 'pink')
    print(circle_3)
    print()
    
    rectangle = Rectangle()
    print(rectangle)
    print()
    
    rectangle.set_coordinate(11, 29)
    rectangle.set_color('yellow')
    rectangle.set_width(-10)
    rectangle.set_height(20)
    print(rectangle)
    print()
    
    rectangle.set_width(100)
    print(rectangle.get_width())
    print(rectangle.get_height())
    print()
    
    print(rectangle.get_area())
    print(rectangle.get_perimetr())
    print()
    
    rectangle_2 = Rectangle(10, 20, 30, -40, 'brown', True)
    print(rectangle_2)
    print()
    
    figures = []
    figures.append(point)
    figures.append(circle_2)
    figures.append(rectangle)
    print(figures)


if __name__ == "__main__":
    main()
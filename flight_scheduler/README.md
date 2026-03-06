# Flight Scheduling System

## Overview
This project implements a simple flight scheduling system using Object-Oriented Programming (OOP) concepts in Python. It allows users to manage flights, detect conflicts, and sort flights by time.

## Features
- Add, search, and list flights.
- Support for domestic and international flights (inheritance and polymorphism).
- Conflict detection based on scheduled times.
- Sort flights using heap sort (from Task2).
- Persistent storage using JSON.

## OOP Concepts Demonstrated
- **Encapsulation**: Private attributes with getter/setter properties.
- **Inheritance**: `DomesticFlight` and `InternationalFlight` inherit from `Flight`.
- **Polymorphism**: `display_info()` behaves differently for each flight type.
- **Abstraction**: `DataManager` is an abstract base class.
- **Class Methods**: `Flight.from_dict()` for object creation.
- **Static Methods**: Date/time conversion helpers.
- **Custom Exceptions**: `SchedulingConflictError` (not fully implemented in the preliminary code).

## How to Run
1. Run `python ui.py`.
2. Run `Flightdispatch.exe`.

## Modules
- `flight.py`: Flight class hierarchy.
- `airport.py`: Airport class managing flight collection.
- `scheduler.py`: Scheduling logic with conflict detection.
- `data_manager.py`: Data persistence (JSON).
- `ui.py`: Command-line user interface.
- `main.py`: Application entry point.

## Future Improvements
- Add graphical user interface (GUI).
- Implement more sophisticated conflict resolution.
- Integrate with real-time flight data APIs.
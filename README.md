# Premier League Match Simulator

#### Video Demo: https://youtu.be/Pf2QYRsyqHg

#### Description:

The project consists of the following files:

- **project.py** - Contains the complete application logic, including data loading, user interaction, match simulation, and the final match summary.
- **test_project.py** - Contains unit tests written with pytest for the project's functions.
- **players.csv** - Stores information about football players, including their names, positions, and teams.
- **teams.csv** - Stores the list of teams together with their attacking and defensive ratings.
- **requirements.txt** - The project uses only Python's standard library and therefore has no external dependencies.

This application loads data from CSV files. One file contains information about Premier League teams, including their attacking and defensive ratings, while another file stores information about players. This allows the simulatr to randomly select goal scorers and generate different match events, producing unique match outcomes every time the program is executed.

The user selects two Premier League teams by entering their corresponding numbers. The first selected team becomes the home team, while the second becomes the away team. After the teams are chosen, the program simulates an entire football match in just a few seconds. During the simulation, it displays events such as corner kicks, goals, the names of the goal scorers, and the minute in which each event occurs. Once the match is finished, the program presents a full-time summary, including the final score, total shots, corner kicks, goals, and a list of goal scorers for each team.

I decided to use CSV files because they are easy to edit and can be easily loaded into Python dictionaries using the built-in CSV module. The application is divided into several functions, each responsible for a specific task. This makes the code easier to understand, maintain, and test. Randomness is used throughout the simulation to ensure that every match produces diferent results while still reflecting differences in team quality through each team's attack and defence ratings.

This project allowed me to practice working with CSV files and organizing a larger Python application into multiple reusable functions. It also helped me improve my understanding of Python, program structure, input validation, and unit testing with pytest.

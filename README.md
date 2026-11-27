Stochastic Virus Contagion Simulator in a Population

Context
The problem we are trying to understand is how a virus can spread through a population and how different conditions can affect the number of infected people. It can be difficult to predict exactly how an outbreak will develop because people interact randomly and not everyone gets infected after being exposed. This simulation helps us represent this situation and see how the number of infected people changes over time.

The project consists of creating a simulation to see how a disease can spread through a population. Each person can be in one of two states: Susceptible (S), meaning they can get infected; or Infected (I), meaning they have the disease and can infect others.

The simulation moves forward one day at a time. Every day, people have random contacts. If a susceptible person comes into contact with an infected person, there is a certain probability that they will become infected. This allows us to see how the number of infections changes over time and what happens when we change conditions such as the probability of infection or contact.

General Algorithm

1. Menu, User Input, and Initialization
First, the program runs automated tests and displays an interactive menu where the user can configure simulation parameters (such as the probability of contagion, contact probability, and visual grid columns), view previous saved simulations, or start a new simulation. When starting a simulation, the program asks the user to enter the main values, such as the total population, the initial number of infected people, and how many days the simulation should run. Then, a list of people and a 2D matrix grid are created and displayed using colors in the terminal. At the beginning, most people are Susceptible, while the number of people defined as initially infected are set as Infected.

2. Daily Simulation
The simulation runs one day at a time. For each infected person, a random contact is selected based on the contact probability. If that person is susceptible, a random number between 0 and 1 is generated. If the number is lower than the infection probability, that person becomes infected.

At the end of each day, the number of Susceptible and Infected people is recorded in a history matrix.

3. Results and File Saving
At the end of the simulation, the program shows a daily summary table with the number of susceptible and infected people, and automatically saves the results with a timestamp into a text file (`reporte_simulacion.txt`). The user can use the results to see how the outbreak develops and when the number of infections reaches its highest point. The user can also run the simulation again with different values from the menu or read previous simulations saved in the file.

How to Run in Terminal
1. Install the required library: `pip install colorama` (or `pip3 install colorama` on Mac)
2. Run the program: `python simulador_contagio.py` (or `python3 simulador_contagio.py` on Mac)

Technical Dependencies
The project uses Python 3.x along with standard libraries and one external package:
- random: Used to generate random contacts and determine whether the virus is transmitted.
- datetime: Used to record the date and time of each simulation.
- os: Used to check whether the file containing previous reports exists.
- colorama: An external library installed through pip, used to add colors to the terminal and make it easier to distinguish between susceptible and infected people, as well as system messages.

How to Execute It (Terminal)
1. Open your terminal (Terminal on macOS or CMD/PowerShell on Windows).
2. Navigate to the project folder using the following command:
   cd path/to/epidemic-spread-simulator
3. Install the external dependency using pip:
   pip install colorama
   (On macOS, use: pip3 install colorama)
4. Run the program:
   python simulador_contagio.py
   (On macOS, use: python3 simulador_contagio.py)

How to Use It
1. When the program starts, it runs the unit tests and displays the main menu (options 1 to 4).
2. (Optional) Select option 2 to modify the contagion probability (0.1–1.0), contact probability (0.1–1.0), or visual matrix columns (5–20).
3. Select option 1 to start a simulation, then enter the total population (10–100), initial infected (1 to population size), and days to simulate (1–15).
4. Review the color-coded 2D grid, daily contagion progression, final summary table, and file confirmation message.
5. Select option 3 to read past simulations stored in reporte_simulacion.txt, or option 4 to exit.

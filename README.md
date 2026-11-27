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
At the end of the simulation, the program shows a daily summary table with the number of susceptible and infected people, and automatically saves the results with a timestamp into a text file (reporte_simulacion.txt). The user can use the results to see how the outbreak develops and when the number of infections reaches its highest point. The user can also run the simulation again with different values from the menu or read previous simulations saved in the file.

How to Run in Terminal
1. Install the required library: pip install colorama (or pip3 install colorama on Mac)
2. Run the program: python simulador_contagio.py (or python3 simulador_contagio.py on Mac)

Technical Dependencies
The project uses standard libraries and one external package:
- random: Used to generate random contacts and determine whether the virus is transmitted.
- datetime: Used to record the date and time of each simulation.
- os: Used to check whether the file containing previous reports exists.
- colorama: An external library installed through pip, used to add colors to the terminal and make it easier to distinguish between susceptible and infected people, as well as system messages.

How to Execute It (Terminal)
1. Open your terminal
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

Example of Use

[TEST] Pruebas unitarias de contagio: PASADAS

=============================================
MENU PRINCIPAL - SIMULADOR VIRAL
=============================================
1. Ejecutar nueva simulacion
2. Configurar parametros (Contagio: 0.4, Contacto: 0.5, Cols: 10)
3. Leer historial de simulaciones guardadas
4. Salir
Selecciona una opcion (1-4): 1

=============================================
EJECUTANDO SIMULACION DE CONTAGIO
=============================================
Poblacion total (10-100): 99
Infectados iniciales (1-99): 3
Dias a simular (1-15): 15

--- REPRESENTACION MATRICIAL DE LA POBLACION ---
I I I S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S
S S S S S S S S S S

--- AVANCE DIARIO DE SIMULACION ---
Dia 00 | Susceptibles: 96 | Infectados: 03
Dia 01 | Susceptibles: 96 | Infectados: 03
Dia 02 | Susceptibles: 94 | Infectados: 05
Dia 03 | Susceptibles: 94 | Infectados: 05
Dia 04 | Susceptibles: 94 | Infectados: 05
Dia 05 | Susceptibles: 93 | Infectados: 06
Dia 06 | Susceptibles: 93 | Infectados: 06
Dia 07 | Susceptibles: 92 | Infectados: 07
Dia 08 | Susceptibles: 89 | Infectados: 10
Dia 09 | Susceptibles: 88 | Infectados: 11
Dia 10 | Susceptibles: 82 | Infectados: 17
Dia 11 | Susceptibles: 81 | Infectados: 18
Dia 12 | Susceptibles: 78 | Infectados: 21
Dia 13 | Susceptibles: 76 | Infectados: 23
Dia 14 | Susceptibles: 74 | Infectados: 25
Dia 15 | Susceptibles: 71 | Infectados: 28

--- REPORTE FINAL DE LA SIMULACION ---
Dia | S  | I
---------------
00  | 96 | 03
01  | 96 | 03
02  | 94 | 05
03  | 94 | 05
04  | 94 | 05
05  | 93 | 06
06  | 93 | 06
07  | 92 | 07
08  | 89 | 10
09  | 88 | 11
10  | 82 | 17
11  | 81 | 18
12  | 78 | 21
13  | 76 | 23
14  | 74 | 25
15  | 71 | 28

[ARCHIVO] Guardado exitosamente en 'reporte_simulacion.txt'.

=============================================
MENU PRINCIPAL - SIMULADOR VIRAL
=============================================
1. Ejecutar nueva simulacion
2. Configurar parametros (Contagio: 0.4, Contacto: 0.5, Cols: 10)
3. Leer historial de simulaciones guardadas
4. Salir
Selecciona una opcion (1-4): 

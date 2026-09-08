Stochastic Virus Contagion Simulator in a Population
Context
The problem we are trying to understand is how a virus can spread through a population and how different conditions can affect the number of infected people. It can be difficult to predict exactly how an outbreak will develop because people interact randomly and not everyone gets infected after being exposed. This simulation helps us represent this situation and see how the number of infected people changes over time.
The project consists of creating a simulation to see how a disease can spread through a population. Each person can be in one of three states: Susceptible (S), meaning they can get infected; Infected (I), meaning they have the disease and can infect others; or Recovered/Immune (R), meaning they have recovered and are no longer able to get infected.

The simulation moves forward one day at a time. Every day, people have a few random contacts. If a susceptible person comes into contact with an infected person, there is a certain probability that they will become infected.

After a certain number of days, infected people recover and become immune. This allows us to see how the number of infections changes over time and what happens when we change conditions such as the probability of infection.

General Algorithm
1. User Input and Initialization
First, the program asks the user to enter the main values for the simulation, such as the total population (N), the initial number of infected people (I0), the probability of infection (Pc), the number of days needed to recover (D), the number of contacts each infected person has per day (K), and how many days the simulation should run.
Then, a list of people is created. At the beginning, most people are Susceptible, while the number of people defined as initially infected are set as Infected.

2. Daily Simulation
The simulation runs one day at a time. For each infected person, K random people are selected as contacts. If one of those people is susceptible, a random number between 0 and 1 is generated. If the number is lower than the infection probability, that person becomes infected.
The simulation also keeps track of how many days each infected person has been sick. When they reach the number of days defined for recovery, their state changes from Infected to Recovered/Immune.

At the end of each day, the number of Susceptible, Infected, and Recovered people is recorded.

3. Results
At the end of the simulation, the program shows a daily summary and a graph with the number of susceptible, infected, and recovered people.
The user can use the results to see how the outbreak develops, when the number of infections reaches its highest point, and how the number of infected people eventually decreases. The user can also run the simulation again with different values to compare how changing the conditions affects the spread of the virus.

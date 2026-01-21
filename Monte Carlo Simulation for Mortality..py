import numpy as np
import matplotlib.pyplot as plt

# Parameters
n_policyholders = 10000
initial_age = 40
n_years = 30
base_mortality_rate = 0.002   # 0.2% annual mortality
mortality_increase = 0.05     # 5% increase per year
n_simulations = 1000

# To store simulation results
deaths_each_year = np.zeros((n_simulations, n_years))

for sim in range(n_simulations):
    alive = np.ones(n_policyholders, dtype=bool)
    qx = base_mortality_rate

    for year in range(n_years):
        # Random uniform numbers for all alive policyholders
        random_vals = np.random.rand(np.sum(alive))
        deaths = random_vals < qx  # Compare with mortality rate
        deaths_each_year[sim, year] = np.sum(deaths)
        
        # Update alive array
        alive_indices = np.where(alive)[0]
        alive[alive_indices[deaths]] = False

        # Mortality increases with age
        qx *= (1 + mortality_increase)

# Average number of deaths per year across simulations
avg_deaths = deaths_each_year.mean(axis=0)

# Plot results
plt.figure(figsize=(8,5))
plt.plot(range(1, n_years + 1), avg_deaths, marker='o')
plt.title('Expected Annual Deaths (Monte Carlo Simulation)')
plt.xlabel('Year')
plt.ylabel('Average Deaths')
plt.grid(True)
plt.show()

# Compute survival rate
total_survivors = n_policyholders - deaths_each_year.cumsum(axis=1)
avg_survivors = total_survivors.mean(axis=0)

plt.figure(figsize=(8,5))
plt.plot(range(1, n_years + 1), avg_survivors)
plt.title('Expected Survivors Over Time')
plt.xlabel('Year')
plt.ylabel('Average Number of Survivors')
plt.grid(True)
plt.show()


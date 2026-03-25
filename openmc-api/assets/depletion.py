"""
OpenMC Depletion Template

This template demonstrates how to perform burnup/depletion calculations
in OpenMC. Depletion tracks isotopic changes over time due to fission,
decay, and neutron capture.

Reference: depletion.rst
"""

import openmc
import openmc.deplete

# ========================================
# GEOMETRY AND MATERIALS
# ========================================

# Define fissionable materials (must have fissionable nuclides)
fuel = openmc.Material(name='fuel')
fuel.add_nuclide('U235', 0.03)
fuel.add_nuclide('U238', 0.97)
fuel.add_nuclide('O16', 2.0)  # UO2 fuel
fuel.set_density('g/cm3', 10.5)
fuel.depletable = True  # IMPORTANT: Mark as depletable

# Non-depletable materials (clad, water, etc.)
clad = openmc.Material(name='cladding')
clad.add_nuclide('Zr90', 0.52)
clad.add_nuclide('Zr91', 0.11)
clad.set_density('g/cm3', 6.5)

water = openmc.Material(name='water')
water.add_nuclide('H1', 2.0)
water.add_nuclide('O16', 1.0)
water.set_density('g/cm3', 1.0)

materials = openmc.Materials([fuel, clad, water])

# ========================================
# GEOMETRY (Simplified pin cell)
# ========================================

fuel_radius = openmc.ZCylinder(r=0.4)
clad_outer = openmc.ZCylinder(r=0.45)
boundary = openmc.rectangular_prism(1.0, 1.0, boundary_type='reflective')

fuel_cell = openmc.Cell(fill=fuel, region=-fuel_radius)
clad_cell = openmc.Cell(fill=clad, region=+fuel_radius & -clad_outer)
water_cell = openmc.Cell(fill=water, region=+clad_outer & boundary)

geometry = openmc.Geometry([fuel_cell, clad_cell, water_cell])

# ========================================
# SETTINGS
# ========================================

settings = openmc.Settings()
settings.run_mode = 'eigenvalue'
settings.batches = 100
settings.inactive = 10
settings.particles = 10000

source = openmc.Source()
source.space = openmc.stats.Point((0, 0, 0))
settings.source = source

# ========================================
# DEPLETION SETTINGS
# ========================================

# Create model
model = openmc.Model(geometry, materials, settings)

# Time steps (in days) for depletion calculation
# Power density in W/g
time_steps = [1.0, 2.0, 5.0, 10.0, 20.0]  # Cumulative or incremental?
power = 40.0  # W/g

# Chain file (decay chains, fission yields, etc.)
# Available from OpenMC data repository
chain_file = 'chain_endfb71_pwr.xml'

# ========================================
# DEPLETION ALGORITHMS
# ========================================

# Choose depletion algorithm:
# 1. Predictor (CE/CM) - Fast, less accurate
# 2. CECM (Crank-Nicolson) - Better accuracy
# 3. CF4 - Higher order
# 4. EPCR - Even higher order

# Example using CECM (recommended)
operator = openmc.deplete.Operator(model, chain_file)

# Run depletion
openmc.deplete.cecm(
    operator,
    time_steps,
    power_density=power
)

# Alternative algorithms:
# openmc.deplete.predictor(operator, time_steps, power_density=power)
# openmc.deplete.cf4(operator, time_steps, power_density=power)
# openmc.deplete.epcr(operator, time_steps, power_density=power)

# ========================================
# RESTART DEPLETION
# ========================================

"""
To restart a depletion calculation from a previous run:

operator = openmc.deplete.RestartOperator(
    'depletion_results.h5',
    model,
    chain_file
)

continue_steps = [10.0, 20.0, 40.0]
openmc.deplete.cecm(operator, continue_steps, power_density=power)
"""

# ========================================
# POST-PROCESSING DEPLETION RESULTS
# ========================================

"""
# Load depletion results
results = openmc.deplete.Results('depletion_results.h5')

# Get material composition at specific time
time = results[0, 'time'][0]  # First time step
nuc_dict = results.get_material(fuel.id, time)

print(f"Composition at {time} days:")
for nuc, atoms in nuc_dict.items():
    print(f"  {nuc}: {atoms:.3e}")

# Get k-effective over time
keff = results.get_eigenvalues()
print("k-effective over time:")
for i, (time, k) in enumerate(zip(time_steps, keff)):
    print(f"  Step {i+1}: t={time:.1f} days, k={k:.5f}")

# Plot isotope evolution
import matplotlib.pyplot as plt

# Get isotope evolution
u235_atoms = results.get_atoms(fuel.id, 'U235')
pu239_atoms = results.get_atoms(fuel.id, 'Pu239')

plt.figure()
plt.plot(time_steps, u235_atoms, label='U235')
plt.plot(time_steps, pu239_atoms, label='Pu239')
plt.xlabel('Time (days)')
plt.ylabel('Number of atoms')
plt.legend()
plt.title('Isotope Evolution')
plt.show()
"""

# ========================================
# COMMON DEPLETION OPTIONS
# ========================================

"""
# Track additional isotopes beyond burnup chain
operator.burnable_mats[0].volume = 100.0  # Set material volume

# Reduce number of isotopes tracked (faster)
openmc.deplete.Operator(..., fission_q='default')

# Use Python-based chain (slower, more flexible)
# (See depletion.rst for details)
"""

print("Depletion template created!")
print("\nIMPORTANT:")
print("1. Set fuel.depletable = True for depletable materials")
print("2. Download chain file from OpenMC data repository")
print("3. Set OPENMC_CROSS_SECTION environment variable")
print("4. Run: python your_script.py")
print("\nResults saved to 'depletion_results.h5'")

"""
OpenMC Simple Geometry Template

This template provides a basic structure for creating an OpenMC model.
Replace placeholders with your specific parameters.

NOTE: This is a template. Always verify API details in the documentation
before modifying parameters.
"""

import openmc

# ========================================
# MATERIALS
# ========================================
# Reference: materials.rst

# Define fuel material
fuel = openmc.Material(name='fuel')
fuel.add_nuclide('U235', 0.03)  # 3% enrichment
fuel.add_nuclide('U238', 0.97)
fuel.set_density('g/cm3', 10.5)

# Define cladding material
clad = openmc.Material(name='cladding')
clad.add_nuclide('Zr90', 0.52)
clad.add_nuclide('Zr91', 0.11)
clad.set_density('g/cm3', 6.5)

# Define moderator material (water)
water = openmc.Material(name='water')
water.add_nuclide('H1', 2.0)
water.add_nuclide('O16', 1.0)
water.add_nuclide('B10', 0.0001)  # Boron for reactivity control
water.set_density('g/cm3', 1.0)

# Collect all materials
materials = openmc.Materials([fuel, clad, water])

# ========================================
# GEOMETRY
# ========================================
# Reference: geometry.rst

# Define surfaces
fuel_radius = openmc.ZCylinder(r=0.4, name='fuel surface')
clad_outer_radius = openmc.ZCylinder(r=0.45, name='clad outer surface')
boundary = openmc.rectangular_prism(1.0, 1.0, boundary_type='reflective')

# Define cells
fuel_cell = openmc.Cell(name='fuel')
fuel_cell.fill = fuel
fuel_cell.region = -fuel_radius

clad_cell = openmc.Cell(name='cladding')
clad_cell.fill = clad
clad_cell.region = +fuel_radius & -clad_outer_radius

water_cell = openmc.Cell(name='water')
water_cell.fill = water
water_cell.region = +clad_outer_radius & boundary

# Collect all cells
geometry = openmc.Geometry([fuel_cell, clad_cell, water_cell])

# ========================================
# SETTINGS
# ========================================
# Reference: settings.rst

settings = openmc.Settings()

# Run mode: 'eigenvalue' for k-effective, 'fixed source' for fixed source
settings.run_mode = 'eigenvalue'

# Batches and particles
settings.batches = 100      # Total batches
settings.inactive = 10      # Inactive batches (not used for results)
settings.particles = 10000  # Particles per batch

# Source definition
source = openmc.Source()
source.space = openmc.stats.Point((0, 0, 0))  # Point at origin
source.angle = openmc.stats.Isotropic()        # Isotropic direction
source.energy = openmc.stats.Discrete([14.0e6], [1.0])  # 14 MeV
settings.source = source

# Temperature settings (K)
settings.temperature = {'default': 293.6}

# ========================================
# TALLIES (Optional)
# ========================================
# Reference: tallies.rst

# Create tallies collection
tallies = openmc.Tallies()

# Example: Flux tally in each material
flux_tally = openmc.Tally(name='flux')
flux_tally.scores = ['flux']
flux_tally.filters = [openmc.MaterialFilter([fuel, clad, water])]
tallies.append(flux_tally)

# ========================================
# MODEL AND EXECUTION
# ========================================

# Create model
model = openmc.Model(geometry, materials, settings)
model.tallies = tallies

# Export XML files
model.export_to_xml()

# Run simulation
# openmc.run()

# Post-processing example
# sp = openmc.StatePoint('statepoint.100.h5')
# flux_tally = sp.tallies[1]
# df = flux_tally.get_pandas_dataframe()
# print(df)

print("OpenMC model created successfully!")
print("Run 'openmc.run()' to execute the simulation.")

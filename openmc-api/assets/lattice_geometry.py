"""
OpenMC Lattice Geometry Template

This template demonstrates how to create a lattice structure in OpenMC.
Useful for fuel assemblies, core configurations, etc.

Reference: geometry.rst (Lattices section)
"""

import openmc
import numpy as np

# ========================================
# MATERIALS
# ========================================

# Simplified material definitions
fuel = openmc.Material(name='fuel')
fuel.add_nuclide('U235', 0.03)
fuel.add_nuclide('U238', 0.97)
fuel.set_density('g/cm3', 10.5)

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
# PIN CELL UNIVERSE
# ========================================

# Create pin cell surfaces
fuel_radius = openmc.ZCylinder(r=0.4)
clad_outer = openmc.ZCylinder(r=0.45)

# Create pin cell cells
fuel_cell = openmc.Cell(name='fuel')
fuel_cell.fill = fuel
fuel_cell.region = -fuel_radius

clad_cell = openmc.Cell(name='cladding')
clad_cell.fill = clad
clad_cell.region = +fuel_radius & -clad_outer

water_cell = openmc.Cell(name='water')
water_cell.fill = water
water_cell.region = +clad_outer

# Create pin cell universe
pin_universe = openmc.Universe(universe_id=0)
pin_universe.add_cell(fuel_cell)
pin_universe.add_cell(clad_cell)
pin_universe.add_cell(water_cell)

# ========================================
# LATTICE DEFINITION
# ========================================
# Reference: geometry.rst -> Lattices section

# Create lattice
lattice = openmc.RectLattice()

# Lattice dimensions (number of cells in each direction)
lattice.dimension = (3, 3, 1)  # 3x3 assembly, 1 in z

# Lattice pitch (center-to-center spacing)
pitch = 1.26  # Typical PWR pitch
lattice.pitch = (pitch, pitch, 1.0)

# Lower left corner
lattice.lower_left = (-pitch*1.5, -pitch*1.5, 0)

# Fill lattice with universes
# For 2D: each inner list is a row (y-direction), outer list is columns (x-direction)
# For 3D: add another dimension for z

# Example: 3x3 uniform lattice (all fuel pins)
lattice.universes = [
    [pin_universe, pin_universe, pin_universe],
    [pin_universe, pin_universe, pin_universe],
    [pin_universe, pin_universe, pin_universe],
]

# Alternative: Create guide tube in center
# water_universe = openmc.Universe()
# water_cell = openmc.Cell(fill=water, region=...)
# water_universe.add_cell(water_cell)
#
# lattice.universes = [
#     [pin_universe, pin_universe, pin_universe],
#     [pin_universe, water_universe, pin_universe],
#     [pin_universe, pin_universe, pin_universe],
# ]

# ========================================
# ASSEMBLY CELL AND GEOMETRY
# ========================================

# Create lattice cell
assembly_cell = openmc.Cell(name='assembly')
assembly_cell.fill = lattice

# Create boundary
boundary = openmc.rectangular_prism(pitch*3, pitch*3, boundary_type='vacuum')
assembly_cell.region = boundary

# Create geometry
geometry = openmc.Geometry([assembly_cell])

# ========================================
# SETTINGS
# ========================================

settings = openmc.Settings()
settings.run_mode = 'eigenvalue'
settings.batches = 100
settings.inactive = 10
settings.particles = 10000

source = openmc.Source()
source.space = openmc.stats.Box((-pitch*1.5, -pitch*1.5, 0),
                                (pitch*1.5, pitch*1.5, 1.0))
source.angle = openmc.stats.Isotropic()
settings.source = source

# ========================================
# MODEL
# ========================================

model = openmc.Model(geometry, materials, settings)
model.export_to_xml()

# openmc.run()

print("Lattice geometry created!")
print(f"Lattice dimensions: {lattice.dimension}")
print(f"Pitch: {lattice.pitch}")

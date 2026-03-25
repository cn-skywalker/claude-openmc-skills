"""
OpenMC Tally Examples Template

This template demonstrates various tally configurations in OpenMC.
Tallies are used to collect simulation results (flux, reaction rates, etc.)

Reference: tallies.rst for complete score types and filter combinations
"""

import openmc

# Assume materials and geometry are already defined
# materials = openmc.Materials([...])
# geometry = openmc.Geometry([...])

# ========================================
# TALLY COLLECTION
# ========================================

tallies = openmc.Tallies()

# ========================================
# EXAMPLE 1: Simple Cell Flux
# ========================================

# Flux in specific cells
cell_flux = openmc.Tally(name='cell flux')
cell_flux.scores = ['flux']
cell_flux.filters = [
    openmc.CellFilter([cell1, cell2])  # Define cell1, cell2 elsewhere
]
tallies.append(cell_flux)

# ========================================
# EXAMPLE 2: Energy-Dependent Flux
# ========================================

# Flux binned by energy groups
energy_groups = [0.0, 1e-3, 1.0, 1e6, 14e6]  # Thermal, Epithermal, Fast
energy_flux = openmc.Tally(name='energy flux')
energy_flux.scores = ['flux']
energy_flux.filters = [
    openmc.CellFilter([cell1]),
    openmc.EnergyFilter(energy_groups)
]
tallies.append(energy_flux)

# ========================================
# EXAMPLE 3: Reaction Rates by Material
# ========================================

# Various reaction rates
reaction_tally = openmc.Tally(name='reaction rates')
reaction_tally.scores = [
    'total',      # Total reaction rate
    'absorption', # Absorption
    'fission',    # Fission
    'scatter',    # Scattering
    'capture'     # Radiative capture
]
reaction_tally.filters = [
    openmc.MaterialFilter([fuel, clad, water])
]
tallies.append(reaction_tally)

# ========================================
# EXAMPLE 4: Mesh Tally (Spatial Distribution)
# ========================================

# Flux distribution on a mesh
mesh = openmc.RegularMesh()
mesh.dimension = [50, 50, 20]  # nx, ny, nz
mesh.lower_left = [-25, -25, 0]
mesh.upper_right = [25, 25, 100]

mesh_flux = openmc.Tally(name='mesh flux')
mesh_flux.scores = ['flux']
mesh_flux.filters = [openmc.MeshFilter(mesh)]
tallies.append(mesh_flux)

# ========================================
# EXAMPLE 5: Fission Source Distribution
# ========================================

# Where fissions are occurring
fission_source = openmc.Tally(name='fission source')
fission_source.scores = ['fission']
fission_source.filters = [
    openmc.CellFilter([fuel_cell]),
    openmc.MeshFilter(mesh)
]
tallies.append(fission_source)

# ========================================
# EXAMPLE 6: Current on Surfaces
# ========================================

# Particle current through boundaries
current_tally = openmc.Tally(name='surface current')
current_tally.scores = ['current']
current_tally.filters = [
    openmc.SurfaceFilter([surface1, surface2])  # Define surfaces
]
tallies.append(current_tally)

# ========================================
# EXAMPLE 7: Scattering Angular Distribution
# ========================================

# Scattering moments (P1, P2, etc.)
scatter_moments = openmc.Tally(name='scatter moments')
scatter_moments.scores = ['scatter']
scatter_moments.filters = [
    openmc.CellFilter([fuel_cell]),
    openmc.EnergyFilter(energy_groups),
    openmc.LegendreFilter(order=3)  # P0, P1, P2, P3
]
tallies.append(scatter_moments)

# ========================================
# EXAMPLE 8: Delayed Neutron Precursors
# ========================================

# Delayed neutron production (6-8 groups typically)
delayed_prod = openmc.Tally(name='delayed production')
delayed_prod.scores = ['delayed-nu-fission']
delayed_prod.filters = [openmc.CellFilter([fuel_cell])]
tallies.append(delayed_prod)

# ========================================
# EXAMPLE 9: Energy Function Tally
# ========================================

# Weighted energy spectrum
energies = np.logspace(-3, 7, 100)  # 0.001 eV to 10 MeV
weights = np.ones_like(energies)

energy_func = openmc.Tally(name='energy spectrum')
energy_func.scores = ['flux']
energy_func.filters = [
    openmc.CellFilter([fuel_cell]),
    openmc.EnergyFunctionFilter(energies, weights)
]
tallies.append(energy_func)

# ========================================
# EXAMPLE 10: Combined Filters
# ========================================

# Cell AND Material AND Energy (specific combinations)
# Note: Using multiple filters creates AND condition between them

combined_tally = openmc.Tally(name='combined')
combined_tally.scores = ['fission']
combined_tally.filters = [
    openmc.CellFilter([cell1]),
    openmc.MaterialFilter([fuel]),
    openmc.EnergyFilter([0.0, 1e6])  # Only above 1 MeV
]
tallies.append(combined_tally)

# ========================================
# SETTINGS
# ========================================

settings = openmc.Settings()
settings.run_mode = 'eigenvalue'
settings.batches = 100
settings.inactive = 10
settings.particles = 10000
settings.source = openmc.Source()
settings.source.space = openmc.stats.Point((0, 0, 0))
settings.source.angle = openmc.stats.Isotropic()

# ========================================
# MODEL
# ========================================

model = openmc.Model(geometry, materials, settings)
model.tallies = tallies
model.export_to_xml()

# openmc.run()

print(f"Created {len(tallies)} tallies")
print("Available tally types:")
print("  - Cell/Material tallies")
print("  - Energy binned tallies")
print("  - Mesh tallies")
print("  - Surface current tallies")
print("  - Scattering moment tallies")

# ========================================
# POST-PROCESSING EXAMPLE
# ========================================

"""
# After running simulation:

sp = openmc.StatePoint('statepoint.100.h5')

# Access individual tally
tally = sp.tallies[1]  # First tally
df = tally.get_pandas_dataframe()
print(df)

# Get mean and std dev
flux_values = df['mean'].values
flux_errors = df['std. dev.'].values

# Plotting example
import matplotlib.pyplot as plt
plt.errorbar(range(len(flux_values)), flux_values, yerr=flux_errors)
plt.xlabel('Bin')
plt.ylabel('Flux')
plt.title('Tally Results')
plt.show()
"""

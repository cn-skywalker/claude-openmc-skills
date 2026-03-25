# OpenMC API Quick Reference

This is a quick reference for commonly used OpenMC classes and their methods. **Always verify against full documentation before using.**

## Core Classes

### Materials (`openmc.Material`)

```python
import openmc

# Create a material
mat = openmc.Material()

# Add nuclides (name, atom fraction)
mat.add_nuclide('U235', 0.03)       # ENDF/B-VII.1 names only
mat.add_nuclide('U238', 0.97)

# Set density (value, units)
mat.set_density('g/cm3', 10.5)      # or 'atom/b-cm'

# Material ID (optional)
mat.id = 1
```

**Common Nuclides (ENDF/B-VII.1):**
- `U235`, `U238`, `Pu239`, `Pu240`
- `H1`, `O16`, `Zr90`, `Fe56`
- `C0` (natural carbon), `B10`, `B11`

### Surfaces (`openmc.Surface`)

**Half-space convention:**
- Positive side: surface region (e.g., inside sphere)
- Negative side: complement region

```python
# Planes
x_plane = openmc.XPlane(x0=10.0, boundary_type='vacuum')
y_plane = openmc.YPlane(y0=10.0, boundary_type='reflective')
z_plane = openmc.ZPlane(z0=10.0, boundary_type='periodic')

# Spheres
sphere = openmc.Sphere(r=5.0, boundary_type='vacuum')

# Cylinders
cyl_x = openmc.XCylinder(r=1.0, boundary_type='transmission')
cyl_y = openmc.YCylinder(r=1.0)
cyl_z = openmc.ZCylinder(r=1.0)

# Cones
cone_x = openmc.XCone(r2=10.0, boundary_type='transmission')
```

**Boundary types:**
- `'vacuum'` - Particles leak (removed)
- `'reflective'` - Specular reflection
- `'periodic'` - Periodic boundary
- `'transmission'` - No special handling

### Cells (`openmc.Cell`)

```python
# Create a cell
cell = openmc.Cell()

# Set region (boolean combination of surfaces)
# Use + for OR, - for NOT
cell.fill = mat          # Fill with material
cell.region = +sphere & -cyl_z  # Inside sphere, outside cylinder

# Or fill with universe/lattice
cell.fill = universe
cell.fill = lattice

# Cell ID
cell.id = 1
```

**Region operators:**
- `&` - AND (intersection)
- `|` - OR (union)
- `~` - NOT (complement)
- `+surface` - Positive half-space
- `-surface` - Negative half-space

### Universes (`openmc.Universe`)

```python
# Create universe
univ = openmc.Universe(universe_id=1)

# Add cells to universe
univ.add_cell(cell1)
univ.add_cell(cell2)
```

### Lattices (`openmc.RectLattice`, `openmc.HexLattice`)

```python
# Rectangular lattice
lattice = openmc.RectLattice()
lattice.dimension = (3, 3, 3)  # nx, ny, nz
lattice.lower_left = (-1.5, -1.5, -1.5)
lattice.pitch = (1.0, 1.0, 1.0)

# Fill with universes
lattice.universes = [
    [[univ1, univ2, univ3], ...],  # z=0
    [[...]],                         # z=1
    [[...]]                          # z=2
]
```

### Settings (`openmc.Settings`)

```python
settings = openmc.Settings()

# Run mode
settings.run_mode = 'eigenvalue'   # or 'fixed source'

# Batches and particles
settings.batches = 100
settings.inactive = 10
settings.particles = 10000

# Source definition
source = openmc.Source()
source.space = openmc.stats.Point((0, 0, 0))
source.energy = openmc.stats.Discrete([14.0e6], [1.0])  # eV
settings.source = source

# C API settings
settings.temperature = {'default': 293.6}  # Kelvin
settings.verbosity = 5
```

**Run modes:**
- `'eigenvalue'` - k-effective calculation (criticality)
- `'fixed source'` - Fixed source problem

### Tally (`openmc.Tally`)

```python
tally = openmc.Tally(tally_id=1)
tally.name = 'flux tally'

# Scores (what to measure)
tally.scores = ['flux']  # See tallies.rst for full list

# Filters (where/when to measure)
energy_filter = openmc.EnergyFilter([0.0, 1e6, 14e6])
cell_filter = openmc.CellFilter([cell1, cell2])
tally.filters = [energy_filter, cell_filter]

# Nuclides (optional)
tally.nuclides = ['U235', 'U238']
```

**Common scores:**
- `'flux'` - Neutron flux
- `'total'` - Total reaction rate
- `'scatter'` - Scattering rate
- `'fission'` - Fission rate
- `'nu-fission'` - Neutrons per fission × fission rate
- `'absorption'` - Absorption rate
- `'capture'` - Radiative capture

### Filters (`openmc.Filter` subclasses)

```python
# Cell filter
cell_filter = openmc.CellFilter([cell1, cell2])

# Material filter
mat_filter = openmc.MaterialFilter([mat1, mat2])

# Mesh filter
mesh = openmc.RegularMesh()
mesh.dimension = [10, 10, 10]
mesh.lower_left = [-5, -5, -5]
mesh.upper_right = [5, 5, 5]
mesh_filter = openmc.MeshFilter(mesh)

# Energy filter
energy_filter = openmc.EnergyFilter([0.0, 1e6, 14e6])

# Energy function filter (energy-dependent weight)
energyfunc_filter = openmc.EnergyFunctionFilter(energies, weights)

# Legendre filter (scattering moments)
legendre_filter = openmc.LegendreFilter(order=3)
```

### Model and Execution

```python
# Create model
model = openmc.Model(geometry, materials, settings)

# Add tallies
model.tallies = openmc.Tallies([tally1, tally2])

# Export XML files
model.export_to_xml()

# Run simulation
openmc.run()

# Statepoint file for analysis
sp = openmc.StatePoint('statepoint.100.h5')

# Access tally results
tally = sp.tallies[1]
df = tally.get_pandas_dataframe()
```

## Common Score Types

| Score | Description |
|-------|-------------|
| `flux` | Neutron flux |
| `total` | Total reaction rate |
| `absorption` | Absorption (n,γ + fission) |
| `fission` | Fission reaction |
| `nu-fission` | Production rate |
| `scatter` | Scattering reaction |
| `scatter-p1` | Scattering 1st moment |
| `transport` | Transport cross section |
| `delayed-nu-fission` | Delayed neutron production |
| `prompt-nu-fission` | Prompt neutron production |
| `inverse-velocity` | Inverse neutron velocity |
| `kappa-fission` | Recoverable energy per fission |

**IMPORTANT:** Always check `tallies.rst` for complete list and any score-specific requirements!

## Source Distributions

```python
# Spatial distributions
source.space = openmc.stats.Point((x, y, z))
source.space = openmc.stats.Box((x0, y0, z0), (x1, y1, z1))
source.space = openmc.stats.Fission((sp_file))

# Angular distributions
source.angle = openmc.stats.Isotropic()
source.angle = openmc.stats.Monodirectional((ux, uy, uz))
source.angle = openmc.stats.PolarAzimuthal(mu_func, phi_func)

# Energy distributions
source.energy = openmc.stats.Discrete([e1, e2], [p1, p2])
source.energy = openmc.stats.Uniform(a, b)
source.energy = openmc.stats.Maxwell(temperature)
source.energy = openmc.stats.Watt(a, b)
```

## Important Notes

1. **Units:** cm (length), barn (cross section), eV (energy), K (temperature)
2. **Coordinates:** Right-handed Cartesian, z-axis typically along fuel pin
3. **Nuclide names:** Must match ENDF/B-VII.1 exactly
4. **Always verify** API details in documentation before using
5. **Check examples** in `examples/` directory for working code

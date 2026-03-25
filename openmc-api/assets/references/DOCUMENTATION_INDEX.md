# OpenMC Documentation Index

This file provides a quick reference to the OpenMC documentation. Paths are configurable:
- If `docs_path` is set: `${docs_path}/`
- Default: `/path/to/openmc/docs/source/`

Update your path using:
```
set docs_path=/your/openmc/docs/source
```

## User Guide (`usersguide/`)

### Core Files

| File | Purpose | Key Topics |
|------|---------|------------|
| `basics.rst` | Getting started with OpenMC | Workflow, simple example |
| `settings.rst` | Simulation configuration | Run modes, source definition, parameters |
| `geometry.rst` | Geometry definition | Cells, surfaces, universes, lattices |
| `materials.rst` | Material definition | Nuclides, composition, density |
| `tallies.rst` | Tally definition | Scores, filters, tally types |
| `plots.rst` | Visualization | 2D/3D plots, geometry plots |
| `pythonapi/` | Python API reference | Class and function documentation |

### Specialized Features

| File | Purpose |
|------|---------|
| `depletion.rst` | Burnup/depletion calculations |
| `decay_sources.rst` | Radioactive decay source definitions |
| `variance_reduction.rst` | Weight windows, source biasing |
| `random_ray.rst` | Random ray method |
| `kinetics.rst` | Kinetics calculations |
| `parallel.rst` | Parallel execution |
| `processing.rst` | Post-processing |
| `volume.rst` | Volume calculations |

### Data & Installation

| File | Purpose |
|------|---------|
| `data.rst` | Cross-section data formats and sources |
| `install.rst` | Installation instructions |
| `troubleshoot.rst` | Common issues and solutions |

## Python API (`pythonapi/`)

The Python API reference contains detailed documentation for all OpenMC classes:

### Core Classes
- `openmc.Material` - Material definition
- `openmc.Cell` - Cell definition
- `openmc.Surface` - Surface definition
- `openmc.Universe` - Universe definition
- `openmc.Lattice` - Lattice definition
- `openmc.Settings` - Simulation settings
- `openmc.Source` - Source definition
- `openmc.Tally` - Tally definition
- `openmc.Filter` - Tally filters
- `openmc.Mesh` - Mesh for tallies

### C API (`capi/`)
C language interface documentation

## Examples Directory

Location: `${examples_path}/`

### Example Types

| Directory | Description |
|-----------|-------------|
| `pincell/` | Single fuel pin geometry |
| `assembly/` | Fuel assembly with lattice |
| `lattice/` | Generic lattice examples |
| `pincell_depletion/` | Burnup calculation example |
| `pincell_multigroup/` | Multigroup cross-section example |
| `pincell_pulsed/` | Pulsed source example |
| `pincell_random_ray/` | Random ray method example |
| `jezebel/` | Critical sphere benchmark (Jezebel) |
| `custom_source/` | Custom source definition |
| `parameterized_custom_source/` | Parameterized source |

## Quick Topic Lookup

**"How do I define a material?"** → `materials.rst`
**"How do I create geometry?"** → `geometry.rst`
**"How do I set up a simulation?"** → `settings.rst` + `basics.rst`
**"How do I collect results?"** → `tallies.rst`
**"How do I visualize geometry?"** → `plots.rst`
**"How do I run depletion?"** → `depletion.rst`
**"How do I reduce variance?"** → `variance_reduction.rst`
**"What scores are available?"** → `tallies.rst` (section on scores)
**"How do I use the Python API?"** → `pythonapi/`
**"Example for X?"** → Check relevant directory in `examples/`

## Documentation Reading Tips

1. **Always check the User Guide first** - `usersguide/` has practical explanations
2. **For specific API details** - Check `pythonapi/` for function signatures
3. **For working examples** - The `examples/` directory is invaluable
4. **For advanced features** - Check specialized .rst files (depletion, variance_reduction, etc.)

### Path Configuration

All paths are configurable:
- `${docs_path}/` - Documentation location
- `${examples_path}/` - Examples location
- `${openmc_path}/docs/source/usersguide/` - Full user guide path (if openmc_path is set)

## Common Mistakes to Avoid

1. **Not consulting documentation** - Always read before coding
2. **Assuming API from memory** - OpenMC API has specific conventions
3. **Mixing MCNP syntax** - OpenMC has different surface/cell syntax
4. **Wrong nuclide names** - Must use ENDF/B-VII.1 identifiers
5. **Missing cross-section data** - Need to set OPENMC_CROSS_SECTION environment variable

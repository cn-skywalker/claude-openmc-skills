---
name: openmc-api
description: "Assist with OpenMC (Monte Carlo neutron transport code) API development and usage. TRIGGER when: user asks about OpenMC, works with openmc Python module, or requests nuclear physics/Monte Carlo simulation code. DO NOT TRIGGER when: general Python programming, nuclear theory questions without code context, or other nuclear physics codes like MCNP/Geant4."
license: MIT
vars: {
  openmc_path: "The path to OpenMC source code (default: /path/to/openmc). Set using 'set openmc_path=/your/path' before using the skill."
  docs_path: "The path to OpenMC documentation (default: docs/source). Set using 'set docs_path=/your/openmc/docs/source'."
  examples_path: "The path to OpenMC examples (default: examples). Set using 'set examples_path=/your/openmc/examples'."
}
---

# OpenMC API Development Assistant

This skill helps you develop with OpenMC - a community-developed Monte Carlo neutron and photon transport simulation code. OpenMC is used for nuclear reactor physics, shielding analysis, and medical physics applications.

## Core Principle: Consult Documentation First

**CRITICAL:** Never generate OpenMC API calls from memory or assumptions. Always consult the official documentation before generating code. This prevents hallucinations and ensures correct API usage.

## Documentation Sources

OpenMC documentation is structured as follows:

### User Guide (Main Reference)

Located at `${docs_path}` or default:
- If `openmc_path` is set: `${openmc_path}/docs/source/usersguide/`
- Otherwise: `/path/to/openmc/docs/source/usersguide/` (update this path in your config)

Key files:
- `basics.rst` - Basic concepts and workflow
- `settings.rst` - Simulation settings and run control
- `geometry.rst` - Geometry definition (cells, materials, surfaces)
- `materials.rst` - Material definition and cross-section data
- `tallies.rst` - Tally/score definition for results collection
- `pythonapi/` - Python API reference
- `examples/` - Working examples in `${examples_path}`

## Reading Guide by Topic

### For Geometry Questions
→ Read `${docs_path}/geometry.rst` for cell, material, surface, universe, and lattice definitions
→ Check `${examples_path}/pincell/` and `${examples_path}/lattice/` for working examples

### For Material Questions
→ Read `${docs_path}/materials.rst` for material composition and nuclear data
→ Check `${docs_path}/data.rst` for cross-section data formats

### For Simulation Settings
→ Read `${docs_path}/settings.rst` for run modes, source definitions, and parameters
→ Check `${docs_path}/basics.rst` for the basic workflow

### For Results/Tallies
→ Read `${docs_path}/tallies.rst` for score types, filters, and tally definitions
→ Check `${docs_path}/plots.rst` for visualization options

### For Depletion/Decay
→ Read `${docs_path}/depletion.rst` for burnup calculations
→ Read `${docs_path}/decay_sources.rst` for radioactive decay source definitions

### For Variance Reduction
→ Read `${docs_path}/variance_reduction.rst` for weight windows, source biasing
→ Read `${docs_path}/random_ray.rst` for random ray method

## Workflow Pattern

When helping with OpenMC code:

1. **Understand the goal** - What physics problem are they trying to solve?
2. **Consult documentation** - Read relevant .rst files for the specific API
3. **Check examples** - Look at similar examples in the `examples/` directory
4. **Generate code** - Only after understanding the documented API
5. **Verify syntax** - Ensure parameters match documented values

## Common OpenMC Patterns

### Basic Simulation Flow
```python
import openmc

# Define materials
mat = openmc.Material()
mat.add_nuclide('U235', 1.0)
mat.set_density('g/cm3', 10.5)

# Define geometry
# [Read geometry.rst for cell/surface definitions]

# Define settings
settings = openmc.Settings()
settings.run_mode = 'eigenvalue'
# [Read settings.rst for all options]

# Export and run
model = openmc.Model(geometry, materials, settings)
model.export_to_xml()
openmc.run()
```

### Geometry Structure
```
Materials → Cells → Surfaces → Universes
```
- Material is assigned to Cell
- Cell is bounded by Surfaces (with +/- half-spaces)
- Cells can be grouped into Universes
- Universes can be placed in Lattices

### Tally Structure
```
Tally has:
  - Scores (what to measure: flux, reaction rates)
  - Filters (where to measure: spatial, energy, cell)
  - Nuclides (which nuclides)
```
→ Read `tallies.rst` for complete score type list

## Checking API Existence

Before suggesting any OpenMC function or class:

1. Check if it exists in `${docs_path}/pythonapi/` documentation
2. Verify parameter names and types
3. Check if the function is available in the current OpenMC version
4. If unsure, explicitly tell the user: "I need to verify this API in the documentation"

## When to Ask for Clarification

Ask the user when:
- Their goal is ambiguous (e.g., "simulate a reactor" vs "simulate a PWR pin cell")
- They want an advanced feature not covered in basic docs
- They're mixing OpenMC with other tools (need to clarify integration approach)

## Common Pitfalls

- **Don't assume API similarity** - OpenMC differs from MCNP/Geant4 even for similar concepts
- **Material composition** - Must use nuclide IDs from ENDF/B-VII.1, not generic names
- **Surface orientation** - +/- half-space convention is important
- **Tally filters** - Many scores require specific filter combinations
- **Cross-section data** - Need to set OPENMC_CROSS_SECTION environment variable to valid nuclear data
  - Set it in your terminal: `set OPENMC_CROSS_SECTION=/path/to/your/nuclear_data`
  - Or in Python: `os.environ['OPENMC_CROSS_SECTION'] = '/path/to/your/nuclear_data'`
- **Units** - OpenMC uses specific units (cm for dimensions, barns for cross sections)

## Configuration Guide

### First-time Setup

1. **Set your OpenMC path:**
   ```
   set openmc_path=/path/to/your/openmc
   ```

2. **Set documentation path (optional, defaults to docs/source):**
   ```
   set docs_path=/path/to/your/openmc/docs/source
   ```

3. **Set examples path (optional, defaults to examples):**
   ```
   set examples_path=/path/to/your/openmc/examples
   ```

4. **Set cross-section data path:**
   ```
   set OPENMC_CROSS_SECTION=/path/to/your/nuclear_data
   ```

### Using the Skill

After configuration, the skill will automatically use your paths. All references in documentation will be updated to use:
- `${openmc_path}` - Path to OpenMC source
- `${docs_path}` - Path to documentation
- `${examples_path}` - Path to examples

### Sharing with Team Members

To share this skill with your team:

1. Everyone should set their own `openmc_path` using the `set` command
2. The nuclear data path (`OPENMC_CROSS_SECTION`) should be set individually
3. Git history keeps track of the skill itself, but local configurations are per-user

## Example References

Always check the working examples:
- `${examples_path}/pincell/` - Single fuel pin geometry
- `${examples_path}/assembly/` - Fuel assembly with lattice
- `${examples_path}/lattice/` - Generic lattice examples
- `${examples_path}/pincell_depletion/` - Burnup calculation examples
- `${examples_path}/jezebel/` - Critical sphere benchmark

## Version Considerations

The documentation in:
- If `openmc_path` is set: `${openmc_path}/docs/`
- Otherwise: `/path/to/openmc/docs/` (update this path in your config)

corresponds to the specific OpenMC version in that source tree. Always assume this is the target version unless user specifies otherwise.

## External Resources

For questions beyond local documentation:
- OpenMC GitHub: https://github.com/openmc-dev/openmc
- User mailing list for complex questions
- OpenMC workshop materials for tutorials

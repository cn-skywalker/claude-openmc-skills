# Claude OpenMC Skills Repository

A collection of Claude Code skills for working with OpenMC (Monte Carlo neutron and photon transport code).

## Purpose

OpenMC is a powerful Monte Carlo code for nuclear physics simulations, but its API is complex and extensive. This repository provides Claude Code skills that:

1. **Prevent API hallucinations** - Forces Claude to consult official documentation
2. **Provide structured help** - Topic-based documentation lookup
3. **Offer ready-to-use templates** - Common simulation patterns
4. **Guide best practices** - Based on OpenMC conventions

## Available Skills

### openmc-api

The main skill for OpenMC API development and usage.

**Location:** `openmc-api/`

**Features:**
- Documentation-first approach (no guessing API)
- Topic-based help (geometry, materials, tallies, etc.)
- Code templates for common patterns
- API quick reference
- Examples and verification tools

**Triggers when:**
- Working with OpenMC Python module
- Asking about OpenMC specifically
- Nuclear physics/Monte Carlo simulation code

## Prerequisites

This skill assumes OpenMC source code and documentation are available at:

```
E:\docker_code\openmc-octree-module\openmc\
```

If your installation is elsewhere, update the paths in `openmc-api/SKILL.md`.

## Directory Structure

```
claude-openmc-skills/
├── README.md                  # This file
└── openmc-api/                # Main OpenMC skill
    ├── SKILL.md              # Skill definition (Claude reads this)
    ├── LICENSE.txt             # Skill license
    ├── .README.md             # Skill documentation
    ├── references/            # Reference documentation
    │   ├── DOCUMENTATION_INDEX.md   # Quick lookup for docs
    │   └── API_QUICK_REFERENCE.md    # Common API patterns
    ├── scripts/              # Utility scripts
    │   ├── verify_api.py      # Verify API exists
    │   └── doc_lookup.py      # Documentation lookup tool
    └── assets/               # Code templates
        ├── simple_geometry.py     # Basic pin cell
        ├── lattice_geometry.py    # Fuel assembly
        ├── tally_examples.py      # Tally configurations
        └── depletion.py           # Burnup calculations
```

## Usage with Claude Code

1. **Install the skill:**
   ```
   # Copy to your Claude Code skills directory
   # Location depends on your OS and Claude Code configuration
   ```

2. **Restart Claude Code**

3. **Use the skill:**
   - Just ask Claude about OpenMC
   - It will automatically consult documentation
   - Get accurate API assistance

## Key Concepts

### Documentation-First Approach

This skill's core principle: **Never generate OpenMC API calls from memory.**

Claude will:
1. Check the documentation index
2. Read the relevant .rst files
3. Consult similar examples
4. Only then generate code

### Topic Organization

OpenMC documentation is organized by topic:

| Topic | Documentation | Skill Reference |
|-------|----------------|-----------------|
| Geometry | `geometry.rst` | Cell, surface, lattice |
| Materials | `materials.rst` | Nuclides, composition |
| Settings | `settings.rst` | Run mode, source |
| Tallies | `tallies.rst` | Scores, filters |
| Depletion | `depletion.rst` | Burnup, decay |

### Common Workflows

1. **Creating a new simulation:**
   - Start with `assets/simple_geometry.py`
   - Read relevant documentation
   - Customize for your problem

2. **Understanding an API:**
   - Check `references/API_QUICK_REFERENCE.md`
   - Read specific documentation file
   - Verify parameters

3. **Debugging:**
   - Use `scripts/verify_api.py` to check API existence
   - Consult `troubleshoot.rst`
   - Look at working examples

## Templates

### simple_geometry.py.template

Basic pin cell geometry template:
- Materials (fuel, clad, water)
- Simple cylindrical geometry
- Eigenvalue calculation setup

### lattice_geometry.py.template

Fuel assembly template:
- 2D/3D lattice structures
- Universe-based cell filling
- Configurable dimensions and pitch

### tally_examples.py.template

Comprehensive tally examples:
- Cell/material tallies
- Energy binned tallies
- Mesh tallies
- Surface current tallies
- Scattering moment tallies
- Combined filters

### depletion.py.template

Burnup calculation template:
- Depletable materials setup
- Time step configuration
- Various depletion algorithms
- Result post-processing

## Utility Scripts

### verify_api.py

Check if an OpenMC class or function exists:

```bash
python scripts/verify_api.py Material
python scripts/verify_api.py search sphere
```

### doc_lookup.py

Find relevant documentation for a topic:

```bash
python scripts/doc_lookup.py geometry
python scripts/doc_lookup.py list
python scripts/doc_lookup.py help
```

## Documentation Reference

OpenMC documentation is located at:
```
E:\docker_code\openmc-octree-module\openmc\docs\source\
```

Key directories:
- `usersguide/` - Main user guide (.rst files)
- `pythonapi/` - Python API reference
- `capi/` - C API reference

OpenMC examples are at:
```
E:\docker_code\openmc-octree-module\openmc\examples\
```

## Common Pitfalls to Avoid

1. **Generating API from memory** - Always check documentation first
2. **Wrong nuclide names** - Use ENDF/B-VII.1 identifiers (e.g., 'U235', not 'U-235')
3. **Mixing MCNP syntax** - OpenMC has different conventions
4. **Missing cross-section data** - Set OPENMC_CROSS_SECTION environment variable
5. **Incorrect tally combinations** - Some scores require specific filters

## Contributing

To add new skills or improve existing ones:

1. Follow the same structure (SKILL.md + documentation)
2. Include documentation references
3. Add templates and examples
4. Update README files

## Resources

- **OpenMC GitHub:** https://github.com/openmc-dev/openmc
- **OpenMC Documentation:** https://docs.openmc.org/
- **User Mailing List:** For complex questions
- **OpenMC Workshops:** Comprehensive tutorials

## License

MIT

## Acknowledgments

This skill repository is designed to help users work more effectively with OpenMC by leveraging Claude Code's capabilities while ensuring API accuracy through documentation verification.

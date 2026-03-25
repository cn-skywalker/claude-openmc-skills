# OpenMC Skill Setup Guide

## Quick Start

1. **Install the skill** by copying this directory to your Claude Code skills location
2. **Restart Claude Code**
3. **Configure your paths** (see below)

## Configuration Steps

### Step 1: Set OpenMC Path

Tell the skill where your OpenMC source code is located:

```bash
# Windows
set openmc_path=C:\path\to\openmc

# Or on Unix-like systems
set openmc_path=/path/to/openmc
```

### Step 2: Set Documentation Path (Optional)

If your documentation is in a non-standard location:

```bash
set docs_path=/path/to/your/openmc/docs/source
```

If not set, it defaults to `${openmc_path}/docs/source`

### Step 3: Set Examples Path (Optional)

If your examples are in a non-standard location:

```bash
set examples_path=/path/to/your/openmc/examples
```

If not set, it defaults to `${openmc_path}/examples`

### Step 4: Set Cross-Section Data Path

**Required for running simulations:**

```bash
# Windows
set OPENMC_CROSS_SECTION=C:\path\to\nuclear_data

# Unix-like systems
set OPENMC_CROSS_SECTION=/path/to/nuclear_data
```

### Step 5: Verify Setup

Run the verification script:

```bash
python scripts/verify_api.py --check-config
```

Or check a specific API:

```bash
python scripts/verify_api.py Material
```

## Team Setup

For sharing with your research team:

1. **Git Repository**: The skill itself should be in a Git repository
2. **Individual Configuration**: Each team member sets their own paths
3. **Cross-Section Data**: Typically shared on a network or server

### Example Team Workflow

```bash
# Repository clone
git clone https://github.com/your-team/openmc-skills.git
cd openmc-skills/openmc-api

# Individual setup
set openmc_path=/home/user/openmc
set docs_path=/home/user/openmc/docs/source
set examples_path=/home/user/openmc/examples
set OPENMC_CROSS_SECTION=/data/nuclear_data

# Verify everything works
python scripts/verify_api.py basics
```

## Troubleshooting

### Common Issues

1. **"Documentation not found"**
   - Check if your paths are correct
   - Verify the files exist at the specified locations
   - Run `python scripts/doc_lookup.py list` to see available docs

2. **"API not found"**
   - Run `python scripts/verify_api.py` to check
   - Verify your OpenMC version matches the documentation

3. **"Cross-section error"**
   - Ensure `OPENMC_CROSS_SECTION` is set
   - Verify the nuclear data files exist and are valid

### Reset Configuration

If you need to reset to defaults:

```bash
# Remove the skill configuration
unset openmc_path
unset docs_path
unset examples_path
unset OPENMC_CROSS_SECTION
```

## Using Different OpenMC Versions

If you work with multiple OpenMC versions:

```bash
# For OpenMC v0.14
set openmc_path=/opt/openmc/v0.14
set docs_path=/opt/openmc/v0.14/docs/source

# For OpenMC development
set openmc_path=/home/user/openmc-dev
```

## Environment Variables

The skill uses these environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `openmc_path` | Path to OpenMC source | `/path/to/openmc` |
| `docs_path` | Path to documentation | `${openmc_path}/docs/source` |
| `examples_path` | Path to examples | `${openmc_path}/examples` |
| `OPENMC_CROSS_SECTION` | Path to nuclear data files | Must be set |

## Configuration Persistence

Configuration is session-based. To make it permanent:

1. Add to your shell profile (.bashrc, .zshrc, etc.)
2. Or use Claude Code's settings.json to persist variables
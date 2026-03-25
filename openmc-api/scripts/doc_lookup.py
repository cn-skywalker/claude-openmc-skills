"""
OpenMC Documentation Lookup Helper

This script helps quickly find relevant OpenMC documentation files
based on the topic you're interested in.

Documentation location: Configurable via docs_path environment variable
Default: ${openmc_path}/docs/source/
"""

import os
from pathlib import Path

# Get documentation base path from environment
docs_path = os.environ.get('docs_path', '/path/to/openmc/docs/source')
DOCS_BASE = Path(docs_path)

# Topic to file mapping
TOPIC_MAP = {
    # User Guide
    'basics': 'usersguide/basics.rst',
    'getting started': 'usersguide/basics.rst',
    'workflow': 'usersguide/basics.rst',

    'settings': 'usersguide/settings.rst',
    'run mode': 'usersguide/settings.rst',
    'source': 'usersguide/settings.rst',
    'eigenvalue': 'usersguide/settings.rst',
    'fixed source': 'usersguide/settings.rst',

    'geometry': 'usersguide/geometry.rst',
    'cell': 'usersguide/geometry.rst',
    'surface': 'usersguide/geometry.rst',
    'universe': 'usersguide/geometry.rst',
    'lattice': 'usersguide/geometry.rst',
    'universe': 'usersguide/geometry.rst',

    'material': 'usersguide/materials.rst',
    'materials': 'usersguide/materials.rst',
    'nuclide': 'usersguide/materials.rst',
    'composition': 'usersguide/materials.rst',
    'density': 'usersguide/materials.rst',

    'tally': 'usersguide/tallies.rst',
    'tallies': 'usersguide/tallies.rst',
    'score': 'usersguide/tallies.rst',
    'filter': 'usersguide/tallies.rst',
    'flux': 'usersguide/tallies.rst',

    'plot': 'usersguide/plots.rst',
    'plots': 'usersguide/plots.rst',
    'visualization': 'usersguide/plots.rst',

    'depletion': 'usersguide/depletion.rst',
    'burnup': 'usersguide/depletion.rst',
    'decay': 'usersguide/decay_sources.rst',

    'variance reduction': 'usersguide/variance_reduction.rst',
    'weight window': 'usersguide/variance_reduction.rst',
    'source biasing': 'usersguide/variance_reduction.rst',

    'random ray': 'usersguide/random_ray.rst',

    'kinetics': 'usersguide/kinetics.rst',

    'parallel': 'usersguide/parallel.rst',

    'data': 'usersguide/data.rst',
    'cross section': 'usersguide/data.rst',
    'nuclear data': 'usersguide/data.rst',

    'install': 'usersguide/install.rst',
    'installation': 'usersguide/install.rst',

    'troubleshoot': 'usersguide/troubleshoot.rst',
    'troubleshooting': 'usersguide/troubleshoot.rst',
    'error': 'usersguide/troubleshoot.rst',

    'python': 'pythonapi/',
    'pythonapi': 'pythonapi/',
    'c api': 'capi/',
}

def get_doc_file(topic):
    """Get the documentation file path for a topic."""
    topic_lower = topic.lower()

    # Check exact match first
    if topic_lower in TOPIC_MAP:
        return DOCS_BASE / TOPIC_MAP[topic_lower]

    # Check partial match
    for key, value in TOPIC_MAP.items():
        if topic_lower in key:
            return DOCS_BASE / value

    return None

def find_all_docs():
    """List all available documentation files."""
    docs_dir = DOCS_BASE / 'usersguide'
    if docs_dir.exists():
        return list(docs_dir.glob('*.rst'))
    return []

def print_topic_guide():
    """Print a guide to available topics."""
    print("\nOpenMC Documentation Lookup Guide")
    print("="*60)
    print("\nAvailable topics and their documentation files:\n")

    grouped = {}
    for topic, filepath in TOPIC_MAP.items():
        if filepath.startswith('usersguide/'):
            filename = filepath.replace('usersguide/', '')
            if filename not in grouped:
                grouped[filename] = []
            grouped[filename].append(topic)

    for filename, topics in grouped.items():
        print(f"{filename}:")
        print(f"  Topics: {', '.join(topics)}")

    print("\nAPI References:")
    print("  pythonapi/ - Python API documentation")
    print("  capi/       - C API documentation")

    print("\nExamples:")
    examples_path = os.environ.get('examples_path', '${openmc_path}/examples')
    print(f"  {examples_path}/")

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2 or sys.argv[1] in ['help', '-h', '--help']:
        print_topic_guide()
        sys.exit(0)

    if sys.argv[1] == 'list':
        docs = find_all_docs()
        print(f"\nAvailable documentation files ({len(docs)}):")
        for doc in sorted(docs):
            print(f"  {doc.name}")
        sys.exit(0)

    topic = ' '.join(sys.argv[1:])
    doc_path = get_doc_file(topic)

    if doc_path:
        print(f"\nDocumentation for '{topic}':")
        print(f"File: {doc_path}")
        print(f"\nTo read this file, use:")
        print(f"  read '{doc_path}'")
        print("\nNote: If the file doesn't exist, check your docs_path configuration:")
        print("  set docs_path=/your/openmc/docs/source")
    else:
        print(f"\nNo documentation found for '{topic}'")
        print("\nRun 'python doc_lookup.py help' to see available topics.")
        print("Or 'python doc_lookup.py list' to see all .rst files.")
        print("\nIf no files are found, check your docs_path configuration:")
        print("  set docs_path=/your/openmc/docs/source")

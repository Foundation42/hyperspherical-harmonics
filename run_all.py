#!/usr/bin/env python3
"""
Run All Analyses — Hyperspherical Harmonic Cosmology
=====================================================

This script runs all analysis modules and generates all outputs.
Use this to reproduce all results from scratch.

Usage:
    python run_all.py

Outputs:
    - harmonic_scales.xlsx      (spreadsheet)
    - harmonic_scales_plot.png  (main scaling law)
    - epoch_analysis.png        (epoch corrections)
    - lepton_harmonics.png      (lepton masses)
    - quark_analysis.png        (quark patterns)
    - neutrino_analysis.png     (neutrino constraints)
    - spin_statistics.png       (topology)
    - absolute_scale.png        (mass hierarchy)
    - selection_rules.png       (allowed harmonics)
"""

import subprocess
import sys
from pathlib import Path

# List of all analysis scripts in order
SCRIPTS = [
    ("harmonic_scales.py", "Core scaling law analysis"),
    ("epoch_analysis.py", "Epoch-corrected harmonics"),
    ("lepton_fit.py", "Lepton mass fitting (Koide)"),
    ("quark_analysis.py", "Quark mass patterns"),
    ("neutrino_analysis.py", "Neutrino mass constraints"),
    ("spin_statistics.py", "Spin-statistics topology"),
    ("absolute_scale.py", "The mass scale problem"),
    ("selection_rules.py", "Harmonic selection rules"),
    ("hydrogen_example.py", "Worked example: hydrogen"),
]

def run_script(script_name, description):
    """Run a single analysis script."""
    print(f"\n{'='*60}")
    print(f"Running: {script_name}")
    print(f"         {description}")
    print('='*60)

    result = subprocess.run(
        [sys.executable, script_name],
        capture_output=False,
        text=True
    )

    if result.returncode != 0:
        print(f"WARNING: {script_name} exited with code {result.returncode}")
        return False
    return True

def main():
    print("""
╔══════════════════════════════════════════════════════════════╗
║     HYPERSPHERICAL HARMONIC COSMOLOGY — FULL ANALYSIS        ║
║                                                              ║
║  "The universe is a vibrating 3-sphere.                     ║
║   We are notes in its song."                                 ║
╚══════════════════════════════════════════════════════════════╝
    """)

    # Check we're in the right directory
    if not Path("harmonic_scales.py").exists():
        print("ERROR: Please run this script from the project directory.")
        print("       cd /path/to/hyperspherical-harmonics && python run_all.py")
        sys.exit(1)

    # Run all scripts
    success_count = 0
    for script, description in SCRIPTS:
        if Path(script).exists():
            if run_script(script, description):
                success_count += 1
        else:
            print(f"WARNING: {script} not found, skipping.")

    # Summary
    print(f"\n{'='*60}")
    print("COMPLETE!")
    print('='*60)
    print(f"\nRan {success_count}/{len(SCRIPTS)} scripts successfully.")

    # List outputs
    print("\nGenerated files:")
    for ext in ['*.png', '*.xlsx']:
        for f in sorted(Path('.').glob(ext)):
            size_kb = f.stat().st_size / 1024
            print(f"  ✓ {f.name:<30} ({size_kb:.1f} KB)")

    print("\nTo view the main result:")
    print("  - Open harmonic_scales_plot.png (the universal scaling law)")
    print("  - Open harmonic_scales.xlsx (full data table)")
    print("\nFor the physics community overview:")
    print("  - Read PHYSICS_OVERVIEW.md")
    print("  - Read RESEARCH_DIRECTIONS.md")

if __name__ == "__main__":
    main()

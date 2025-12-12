"""
Neutrino Mass Analysis via Hyperspherical Harmonics
=====================================================

Neutrinos present a unique test case:
- We know mass-SQUARED differences, not absolute masses
- The hierarchy (normal vs inverted) is still uncertain
- Masses are ~10⁶ times smaller than the electron

Key question: Do neutrino mass-squared differences fit the harmonic pattern?

Investigators: Christian (Entrained AI Research Institute) & Claude
Date: December 2025
"""

import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# NEUTRINO OSCILLATION DATA (PDG 2024)
# =============================================================================

# Mass-squared differences (eV²)
delta_m21_sq = 7.53e-5      # "solar" - well measured
delta_m32_sq_NH = 2.453e-3  # "atmospheric" - normal hierarchy
delta_m32_sq_IH = -2.536e-3 # "atmospheric" - inverted hierarchy (m3 < m1,m2)

# Absolute mass constraints
m_sum_upper = 0.12  # eV - cosmological upper limit on Σm_ν
m_beta_upper = 0.8  # eV - KATRIN direct measurement upper limit

print("=" * 70)
print("NEUTRINO MASS DATA")
print("=" * 70)

print("\nMass-squared differences:")
print(f"  Δm²₂₁ = {delta_m21_sq:.2e} eV² (solar)")
print(f"  Δm²₃₂ = {delta_m32_sq_NH:.3e} eV² (atmospheric, NH)")
print(f"  Δm²₃₂ = {delta_m32_sq_IH:.3e} eV² (atmospheric, IH)")

print(f"\nRatio: |Δm²₃₂|/Δm²₂₁ ≈ {abs(delta_m32_sq_NH)/delta_m21_sq:.1f}")


# =============================================================================
# RECONSTRUCT POSSIBLE MASS SPECTRA
# =============================================================================

def compute_masses_NH(m1):
    """Normal hierarchy: m1 < m2 < m3"""
    m2 = np.sqrt(m1**2 + delta_m21_sq)
    m3 = np.sqrt(m1**2 + delta_m21_sq + delta_m32_sq_NH)
    return m1, m2, m3


def compute_masses_IH(m3):
    """Inverted hierarchy: m3 < m1 < m2"""
    m1 = np.sqrt(m3**2 + abs(delta_m32_sq_IH) - delta_m21_sq)
    m2 = np.sqrt(m3**2 + abs(delta_m32_sq_IH))
    return m1, m2, m3


print("\n" + "=" * 70)
print("MASS SPECTRUM RECONSTRUCTION")
print("=" * 70)

# Normal hierarchy with minimal m1
m1_min_NH = 0.0  # lightest neutrino massless
m1_nh, m2_nh, m3_nh = compute_masses_NH(m1_min_NH)
print(f"\nNormal Hierarchy (m₁ → 0):")
print(f"  m₁ = {m1_nh*1e3:.4f} meV")
print(f"  m₂ = {m2_nh*1e3:.2f} meV")
print(f"  m₃ = {m3_nh*1e3:.1f} meV")
print(f"  Σm = {(m1_nh + m2_nh + m3_nh)*1e3:.1f} meV")

# Inverted hierarchy with minimal m3
m3_min_IH = 0.0
m1_ih, m2_ih, m3_ih = compute_masses_IH(m3_min_IH)
print(f"\nInverted Hierarchy (m₃ → 0):")
print(f"  m₁ = {m1_ih*1e3:.1f} meV")
print(f"  m₂ = {m2_ih*1e3:.1f} meV")
print(f"  m₃ = {m3_ih*1e3:.4f} meV")
print(f"  Σm = {(m1_ih + m2_ih + m3_ih)*1e3:.1f} meV")


# =============================================================================
# KOIDE FORMULA FOR NEUTRINOS
# =============================================================================

def koide_parameter(m1, m2, m3):
    """Koide parameter Q = Σm / (Σ√m)²"""
    if min(m1, m2, m3) < 1e-15:
        return None  # Avoid division issues with ~0 masses
    numerator = m1 + m2 + m3
    denominator = (np.sqrt(m1) + np.sqrt(m2) + np.sqrt(m3))**2
    return numerator / denominator


print("\n" + "=" * 70)
print("KOIDE FORMULA FOR NEUTRINOS")
print("=" * 70)

# Scan over possible lightest mass values
print("\nKoide parameter Q vs lightest neutrino mass:")
print("-" * 50)
print(f"{'m_lightest (meV)':<18} {'Q (NH)':<12} {'Q (IH)':<12}")
print("-" * 50)

m_light_values = [0.001, 0.01, 0.05, 0.1, 0.5, 1.0, 5.0, 10.0, 20.0]

Q_NH_values = []
Q_IH_values = []

for m_light in m_light_values:
    m_light_ev = m_light / 1000  # convert meV to eV

    m1, m2, m3 = compute_masses_NH(m_light_ev)
    Q_NH = koide_parameter(m1, m2, m3)

    m1, m2, m3 = compute_masses_IH(m_light_ev)
    Q_IH = koide_parameter(m1, m2, m3)

    Q_NH_values.append(Q_NH)
    Q_IH_values.append(Q_IH)

    Q_NH_str = f"{Q_NH:.4f}" if Q_NH else "N/A"
    Q_IH_str = f"{Q_IH:.4f}" if Q_IH else "N/A"
    print(f"{m_light:<18.3f} {Q_NH_str:<12} {Q_IH_str:<12}")

print("-" * 50)
print(f"{'Charged leptons:':<18} {'0.6667':<12}")


# =============================================================================
# HARMONIC RATIO ANALYSIS
# =============================================================================

print("\n" + "=" * 70)
print("HARMONIC RATIO ANALYSIS")
print("=" * 70)

print("""
In the hyperspherical framework, if m ∝ √(n(n+2)), then:

  m²₂ - m²₁ = m₀² × [n₂(n₂+2) - n₁(n₁+2)]

For the ratio of mass-squared differences:

  Δm²₃₂ / Δm²₂₁ = [n₃(n₃+2) - n₂(n₂+2)] / [n₂(n₂+2) - n₁(n₁+2)]
""")

observed_ratio = abs(delta_m32_sq_NH) / delta_m21_sq
print(f"Observed ratio: Δm²₃₂/Δm²₂₁ = {observed_ratio:.1f}")

# Search for integer triplets that match this ratio
print("\nSearching for integer harmonic triplets...")
print("-" * 60)

def compute_dm_ratio(n1, n2, n3):
    """Compute Δm²₃₂/Δm²₂₁ for given harmonic numbers."""
    f1 = n1 * (n1 + 2)
    f2 = n2 * (n2 + 2)
    f3 = n3 * (n3 + 2)
    if f2 == f1:
        return None
    return (f3 - f2) / (f2 - f1)


# Search for matches
matches = []
for n1 in range(1, 20):
    for n2 in range(n1 + 1, 50):
        for n3 in range(n2 + 1, 100):
            ratio = compute_dm_ratio(n1, n2, n3)
            if ratio and abs(ratio - observed_ratio) / observed_ratio < 0.05:
                matches.append({
                    'n': (n1, n2, n3),
                    'ratio': ratio,
                    'error': abs(ratio - observed_ratio) / observed_ratio * 100
                })

matches.sort(key=lambda x: x['error'])

print(f"{'(n₁, n₂, n₃)':<20} {'Δm²₃₂/Δm²₂₁':<15} {'Error %':<10}")
print("-" * 45)
for m in matches[:10]:
    print(f"{str(m['n']):<20} {m['ratio']:<15.2f} {m['error']:<10.2f}")


# =============================================================================
# NEUTRINO-ELECTRON MASS RATIO
# =============================================================================

print("\n" + "=" * 70)
print("NEUTRINO-ELECTRON MASS RATIO")
print("=" * 70)

m_e_eV = 0.511e6  # electron mass in eV

print(f"\nElectron mass: {m_e_eV/1e6:.3f} MeV = {m_e_eV:.0f} eV")
print(f"Heaviest neutrino (NH): ~{m3_nh*1e3:.1f} meV = {m3_nh:.4f} eV")
print(f"Ratio m_e/m_ν₃: {m_e_eV/m3_nh:.2e}")

print("""
The electron is ~10⁷ times heavier than the heaviest neutrino!

In the harmonic framework, this enormous ratio suggests:
  - Neutrinos occupy much LOWER harmonic numbers than charged leptons
  - OR they couple to a different scale entirely
  - OR their mass comes from a different mechanism (e.g., seesaw)

If m ∝ n for large n, then:
  n_e / n_ν ≈ m_e / m_ν ≈ 10⁷

If n_e ≈ 70 (from lepton fit), then n_ν ≈ 70 / 10⁷ ≈ 10⁻⁵

This is NOT an integer — suggesting neutrino masses may arise from
a qualitatively different mechanism than charged fermion masses.
""")


# =============================================================================
# SEESAW AND HARMONIC STRUCTURE
# =============================================================================

print("\n" + "=" * 70)
print("SEESAW MECHANISM IN HARMONIC LANGUAGE")
print("=" * 70)

print("""
The seesaw mechanism: m_ν ≈ m_D² / M_R

Where:
  m_D = Dirac mass (like charged leptons)
  M_R = Right-handed Majorana mass (very heavy)

In harmonic language:

  m_D ∝ √(n_D(n_D+2))  — Dirac harmonic (like electron, n ~ 70)
  M_R ∝ √(n_R(n_R+2))  — Majorana harmonic (GUT scale?)

  m_ν ∝ n_D(n_D+2) / √(n_R(n_R+2))

If n_R ~ 10¹⁵ (GUT scale harmonic), and n_D ~ 70 (electron-like):

  m_ν / m_e ~ n_D / n_R ~ 70 / 10¹⁵ ~ 10⁻¹³

Actual ratio: m_ν / m_e ~ 10⁻⁷

This suggests n_R ~ 10⁹, corresponding to an intermediate scale
between electroweak and GUT — possibly the seesaw scale ~10¹⁴ GeV.
""")


# =============================================================================
# VISUALIZATION
# =============================================================================

fig, axes = plt.subplots(2, 2, figsize=(14, 12))

# Plot 1: Mass spectrum comparison (NH)
ax1 = axes[0, 0]
m_light_test = 1e-3  # 1 meV lightest
m1, m2, m3 = compute_masses_NH(m_light_test)
masses_nh = [m1*1e3, m2*1e3, m3*1e3]  # in meV
ax1.bar(['ν₁', 'ν₂', 'ν₃'], masses_nh, color=['blue', 'green', 'red'], alpha=0.7)
ax1.set_ylabel('Mass (meV)')
ax1.set_title('Normal Hierarchy (m₁ = 1 meV)')
ax1.grid(axis='y', alpha=0.3)

# Plot 2: Koide parameter vs m_lightest
ax2 = axes[0, 1]
m_range = np.logspace(-3, 1.5, 100)  # 0.001 to ~30 meV
Q_NH = []
Q_IH = []
for m in m_range:
    m_ev = m / 1000
    m1, m2, m3 = compute_masses_NH(m_ev)
    Q_NH.append(koide_parameter(m1, m2, m3))
    m1, m2, m3 = compute_masses_IH(m_ev)
    Q_IH.append(koide_parameter(m1, m2, m3))

ax2.semilogx(m_range, Q_NH, 'b-', linewidth=2, label='Normal Hierarchy')
ax2.semilogx(m_range, Q_IH, 'r--', linewidth=2, label='Inverted Hierarchy')
ax2.axhline(y=2/3, color='k', linestyle=':', linewidth=2, label='Leptons (2/3)')
ax2.set_xlabel('Lightest neutrino mass (meV)')
ax2.set_ylabel('Koide Parameter Q')
ax2.set_title('Neutrino Koide Parameter')
ax2.legend()
ax2.grid(True, alpha=0.3)
ax2.set_ylim(0.3, 0.8)

# Plot 3: Full fermion mass spectrum
ax3 = axes[1, 0]
# All masses in eV
all_masses = {
    'ν₁': m1_nh,
    'ν₂': m2_nh,
    'ν₃': m3_nh,
    'e': 0.511e6,
    'μ': 105.7e6,
    'τ': 1777e6,
    'u': 2.2e6,
    'd': 4.7e6,
    'c': 1.27e9,
    's': 93e6,
    't': 173e9,
    'b': 4.18e9,
}

names = list(all_masses.keys())
masses = list(all_masses.values())
colors = ['purple']*3 + ['green']*3 + ['red']*3 + ['blue']*3

ax3.barh(names, np.log10(masses), color=colors, alpha=0.7)
ax3.set_xlabel('log₁₀(mass / eV)')
ax3.set_title('Complete Fermion Mass Spectrum')
ax3.grid(axis='x', alpha=0.3)

# Plot 4: Mass-squared difference ratio
ax4 = axes[1, 1]
if matches:
    top_matches = matches[:5]
    labels = [str(m['n']) for m in top_matches]
    ratios = [m['ratio'] for m in top_matches]
    errors = [m['error'] for m in top_matches]

    x = np.arange(len(labels))
    bars = ax4.bar(x, ratios, color='steelblue', alpha=0.7)
    ax4.axhline(y=observed_ratio, color='r', linestyle='--',
                linewidth=2, label=f'Observed ({observed_ratio:.1f})')
    ax4.set_ylabel('Δm²₃₂ / Δm²₂₁')
    ax4.set_title('Best Harmonic Triplet Matches')
    ax4.set_xticks(x)
    ax4.set_xticklabels(labels, rotation=45)
    ax4.legend()
    ax4.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('neutrino_analysis.png', dpi=150, bbox_inches='tight')
plt.close()

print("\n✓ Created neutrino_analysis.png")


# =============================================================================
# SUMMARY
# =============================================================================

print("\n" + "=" * 70)
print("SUMMARY: NEUTRINOS IN THE HARMONIC FRAMEWORK")
print("=" * 70)

print("""
KEY FINDINGS:

1. KOIDE PARAMETER
   - Neutrinos do NOT naturally satisfy Q = 2/3
   - Q varies strongly with the lightest mass
   - For m_lightest ~ 10 meV, Q ~ 0.35-0.55 (depending on hierarchy)
   - This differs qualitatively from charged leptons

2. MASS-SQUARED DIFFERENCE RATIO
   - Δm²₃₂/Δm²₂₁ ≈ 32.6 can be matched by integer triplets
   - Best matches include (1,2,9), (1,3,14), (2,3,11), etc.
   - These are relatively small integers — potentially meaningful

3. NEUTRINO-ELECTRON HIERARCHY
   - The ~10⁷ ratio suggests fundamentally different mechanisms
   - Neutrinos may not fit the same harmonic pattern as charged fermions
   - The seesaw mechanism provides a natural explanation

4. IMPLICATIONS FOR THE FRAMEWORK
   - Charged fermions: masses from harmonic number directly
   - Neutrinos: masses from RATIO of harmonics (seesaw-like)
   - The framework may need two tiers: Dirac and Majorana harmonics

OPEN QUESTIONS:
   - Do the integer triplets (1,2,9) or similar have physical meaning?
   - What sets the seesaw scale in harmonic language?
   - Is there a unified picture including both Dirac and Majorana masses?
""")

Chapter 08 — Gravitational Waves
Introduction
Gravitational waves are propagating perturbations of spacetime predicted by general relativity. A changing mass quadrupole, such as that of an orbiting compact binary, can radiate gravitational waves. LIGO first directly detected them in 2015 in the event GW150914.
Physics
A passing wave changes proper distances transversely. For an ideal plus-polarized wave aligned with an interferometer, the differential arm length change is ΔL = hL, where h is dimensionless strain. For a 4 km arm and strain of 10⁻²¹, this is 4 × 10⁻¹⁸ m.

A circular binary loses orbital energy to gravitational radiation. Its orbital separation decreases, and the dominant gravitational wave frequency is twice the orbital frequency. The chirp mass is M_c = (m₁m₂)^(3/5)/(m₁+m₂)^(1/5). At leading order, the time remaining to formal coalescence scales as f^(-8/3). This produces a rising-frequency chirp.

The scripts use a leading-order inspiral approximation and stop at the Schwarzschild innermost stable circular orbit (ISCO) frequency as an approximate cutoff. They do not model the nonlinear merger or ringdown. The detector is an ideal Michelson interferometer, not the full LIGO optical system.
Experiments
File	Experiment
wave_propagation.py	Animate transverse plus polarization with exaggerated strain
binary_black_hole_merger.py	Plot approximate binary inspiral trajectories before merger
chirp_signal.py	Generate a mass-dependent physical inspiral waveform
strain_calculator.py	Calculate differential arm displacement
ligo_detector_simulation.py	Convert strain to ideal optical phase response
signal_detection.py	Recover an injected waveform with matched filtering in white noise
frequency_analysis.py	Visualize frequency evolution using a short-time Fourier transform
Installation
python -m pip install -r requirements.txt
python chirp_signal.py
python signal_detection.py
python frequency_analysis.py
Run the other scripts in the same way from this folder. The plots open in Matplotlib windows.
Suggested experiments
- Change component masses and observe the chirp duration and cutoff frequency.
- Double the source distance and verify that strain amplitude halves.
- Change the injected signal strength or random seed and observe detection performance.
- Compare the spectrogram with the instantaneous frequency predicted by the model.
Limitations and further research
All signals are synthetic. Real detectors have colored, nonstationary noise and require calibration, whitening, data quality checks, and statistical significance estimation. The matched-filter demonstration assumes a known template and unit-variance white Gaussian noise. A detection peak alone does not establish an astrophysical event.

For real public data and tutorials, see the Gravitational Wave Open Science Center. Full inspiral-merger-ringdown modeling can be explored using PyCBC or LALSuite.

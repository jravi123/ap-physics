# Unit 3: Inclined Planes, Friction & Hooke's Law

In this unit we explore two foundational mechanics setups: a block sliding down an **inclined plane** with friction, and a mass oscillating on a **Hooke's Law spring**.

## 1. Inclined Plane & Friction Lab

On a ramp tilted at angle $\theta$, gravity $mg$ splits into two components relative to the ramp surface:
* **Parallel component (pulls down the ramp):** $F_{\parallel} = mg \sin\theta$
* **Perpendicular component (balanced by Normal Force):** $N = mg \cos\theta$

Static and kinetic friction oppose motion with magnitude up to $f_{\max} = \mu N = \mu mg \cos\theta$. The block begins sliding when:

$$\tan\theta > \mu$$

Drag the block up the ramp and release it, or vary the **Incline Angle ($\theta$)** and **Friction ($\mu$)** sliders below to find the exact tipping angle where sliding begins!

```physics-sim
{
  "scenario": "incline",
  "title": "Inclined Plane: Force Decomposition & Friction",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "mass1": 3,
  "inclineDeg": 28,
  "friction": 0.2,
  "showVectors": true
}
```

## 2. Hooke's Law & Simple Harmonic Motion

An ideal spring pulls back toward its equilibrium position ($x = 0$) with a restoring force proportional to displacement:

$$F_s = -kx$$

Combining Hooke's Law with Newton's Second Law ($m\ddot{x} = -kx$) produces sinusoidal oscillation with angular frequency $\omega = \sqrt{k/m}$ and period:

$$T = 2\pi \sqrt{\frac{m}{k}}$$

Pull the mass horizontally away from $x = 0$ and release to observe **Simple Harmonic Motion (SHM)**. Notice how stiffer springs (larger $k$) oscillate faster while heavier masses (larger $m$) oscillate more slowly!

```physics-sim
{
  "scenario": "spring",
  "title": "Hooke's Law: Pull & Release Harmonic Oscillator",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "springK": 30,
  "damping": 0.02,
  "showVectors": true
}
```

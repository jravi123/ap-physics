# Unit 7: Oscillations (Simple Harmonic Motion)
## AP Physics 1 — Restoring Forces, Periods & Energy Exchange

* **7.1** Defining Simple Harmonic Motion ($a = -\omega^2 x$)
* **7.2** Period & Frequency of Mass-Spring Systems & Simple Pendulums
* **7.3** Sinusoidal Kinematics Graphs ($x, v, a$ vs. $t$)
* **7.4** Energy of Simple Harmonic Oscillators

> **Big Idea:** SHM arises whenever a **linear restoring force** pulls an object back toward equilibrium proportional to displacement — yielding an amplitude-independent period $T$.

---

## 7.1 Defining Simple Harmonic Motion (SHM)

$$F_{\text{net}} = -k x \implies a(x) = -\frac{k}{m} x = -\omega^2 x$$

* **At Equilibrium ($x = 0$):** Net force $= 0$, acceleration $= 0$, speed $|v| = v_{\max}$ is **maximum**!
* **At Turning Points ($x = \pm A$):** Velocity $v = 0$, while restoring force and acceleration $|a| = a_{\max}$ are **maximum**!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "div-71",
      "type": "line",
      "x1": 455,
      "y1": 20,
      "x2": 455,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-sp71",
      "type": "label",
      "x": 35,
      "y": 34,
      "text": "Spring SHM: F_s = -kx always points to x = 0",
      "color": "#2563eb"
    },
    {
      "id": "wall-71",
      "type": "line",
      "x1": 45,
      "y1": 55,
      "x2": 45,
      "y2": 310,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "eq-71",
      "type": "line",
      "x1": 245,
      "y1": 50,
      "x2": 245,
      "y2": 315,
      "dashed": true,
      "color": "#16a34a"
    },
    {
      "id": "lbl-eq71",
      "type": "label",
      "x": 226,
      "y": 332,
      "text": "x = 0",
      "color": "#16a34a"
    },
    {
      "id": "sp-comp",
      "type": "spring",
      "x1": 45,
      "y1": 85,
      "x2": 130,
      "y2": 85,
      "coils": 7,
      "color": "#dc2626"
    },
    {
      "id": "blk-comp",
      "type": "block",
      "x": 130,
      "y": 62,
      "w": 52,
      "h": 46,
      "color": "#dc2626",
      "label": "-A"
    },
    {
      "id": "f-comp",
      "type": "vector",
      "x1": 182,
      "y1": 85,
      "x2": 265,
      "y2": 85,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fcomp",
      "type": "label",
      "x": 275,
      "y": 90,
      "text": "F_s max → (v=0)",
      "color": "#dc2626"
    },
    {
      "id": "sp-eq",
      "type": "spring",
      "x1": 45,
      "y1": 180,
      "x2": 219,
      "y2": 180,
      "coils": 7,
      "color": "#16a34a"
    },
    {
      "id": "blk-eq",
      "type": "block",
      "x": 219,
      "y": 157,
      "w": 52,
      "h": 46,
      "color": "#16a34a",
      "label": "0"
    },
    {
      "id": "v-eq",
      "type": "vector",
      "x1": 271,
      "y1": 180,
      "x2": 365,
      "y2": 180,
      "color": "#2563eb",
      "label": "v_max (F_s=0)"
    },
    {
      "id": "sp-str",
      "type": "spring",
      "x1": 45,
      "y1": 275,
      "x2": 310,
      "y2": 275,
      "coils": 7,
      "color": "#7c3aed"
    },
    {
      "id": "blk-str",
      "type": "block",
      "x": 310,
      "y": 252,
      "w": 52,
      "h": 46,
      "color": "#7c3aed",
      "label": "+A"
    },
    {
      "id": "f-str",
      "type": "vector",
      "x1": 310,
      "y1": 275,
      "x2": 225,
      "y2": 275,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fstr",
      "type": "label",
      "x": 368,
      "y": 280,
      "text": "← F_s max",
      "color": "#dc2626"
    },
    {
      "id": "t-pend71",
      "type": "label",
      "x": 485,
      "y": 34,
      "text": "Simple Pendulum (small θ)",
      "color": "#0d9488"
    },
    {
      "id": "ceil-p71",
      "type": "line",
      "x1": 525,
      "y1": 55,
      "x2": 655,
      "y2": 55,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "vert-p71",
      "type": "line",
      "x1": 585,
      "y1": 55,
      "x2": 585,
      "y2": 265,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "string-p71",
      "type": "line",
      "x1": 585,
      "y1": 55,
      "x2": 655,
      "y2": 225,
      "dashed": false,
      "color": "#0d9488"
    },
    {
      "id": "bob-p71",
      "type": "circle",
      "cx": 655,
      "cy": 225,
      "r": 16,
      "color": "#0d9488"
    },
    {
      "id": "t-vec-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 622,
      "y2": 148,
      "color": "#d97706",
      "label": "T"
    },
    {
      "id": "mg-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 655,
      "y2": 318,
      "color": "#2563eb",
      "label": "mg"
    },
    {
      "id": "rest-p71",
      "type": "vector",
      "x1": 655,
      "y1": 225,
      "x2": 588,
      "y2": 254,
      "color": "#dc2626"
    },
    {
      "id": "lbl-rest71",
      "type": "label",
      "x": 476,
      "y": 292,
      "text": "Restoring: mg sinθ",
      "color": "#dc2626"
    },
    {
      "id": "lbl-th71",
      "type": "label",
      "x": 598,
      "y": 122,
      "text": "θ",
      "color": "#64748b"
    }
  ]
}
```

---

## 7.2 Period & Frequency of SHM Oscillators

$$T_s = 2\pi\sqrt{\frac{m}{k}}, \qquad T_p = 2\pi\sqrt{\frac{L}{g}} \; (\text{small angle}), \qquad f = \frac{1}{T}$$

* **Independence from Amplitude:** Doubling amplitude $A$ does **NOT** change $T_s$ or $T_p$ (the object travels farther, but accelerates proportionally harder!).
* **Pendulum $T_p$** does NOT depend on bob mass $m$; **Spring $T_s$** does NOT depend on gravity $g$ (same period on the Moon or hung vertically!).

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "div-72",
      "type": "line",
      "x1": 360,
      "y1": 20,
      "x2": 360,
      "y2": 310,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-sp72",
      "type": "label",
      "x": 42,
      "y": 38,
      "text": "Spring-Mass: T_s = 2π √(m / k)",
      "color": "#2563eb"
    },
    {
      "id": "ceil-s72",
      "type": "line",
      "x1": 110,
      "y1": 62,
      "x2": 240,
      "y2": 62,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "sp-72",
      "type": "spring",
      "x1": 175,
      "y1": 62,
      "x2": 175,
      "y2": 170,
      "coils": 7,
      "color": "#0d9488",
      "label": "k"
    },
    {
      "id": "blk-72",
      "type": "block",
      "x": 135,
      "y": 170,
      "w": 80,
      "h": 52,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "s72-1",
      "type": "label",
      "x": 24,
      "y": 258,
      "text": "✓ Depends on: mass m, stiffness k",
      "color": "#16a34a"
    },
    {
      "id": "s72-2",
      "type": "label",
      "x": 24,
      "y": 292,
      "text": "✗ No effect: gravity g, amplitude A",
      "color": "#dc2626"
    },
    {
      "id": "t-p72",
      "type": "label",
      "x": 395,
      "y": 38,
      "text": "Simple Pendulum: T_p = 2π √(ℓ / g)",
      "color": "#7c3aed"
    },
    {
      "id": "ceil-p72",
      "type": "line",
      "x1": 475,
      "y1": 62,
      "x2": 605,
      "y2": 62,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "vert-p72",
      "type": "line",
      "x1": 540,
      "y1": 62,
      "x2": 540,
      "y2": 218,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "str-p72",
      "type": "line",
      "x1": 540,
      "y1": 62,
      "x2": 605,
      "y2": 195,
      "dashed": false,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-l72",
      "type": "label",
      "x": 582,
      "y": 130,
      "text": "length ℓ",
      "color": "#7c3aed"
    },
    {
      "id": "bob-72",
      "type": "circle",
      "cx": 605,
      "cy": 195,
      "r": 18,
      "color": "#d97706"
    },
    {
      "id": "g-vec72",
      "type": "vector",
      "x1": 465,
      "y1": 115,
      "x2": 465,
      "y2": 190,
      "color": "#2563eb",
      "label": "g"
    },
    {
      "id": "p72-1",
      "type": "label",
      "x": 382,
      "y": 258,
      "text": "✓ Depends on: length ℓ, gravity g",
      "color": "#16a34a"
    },
    {
      "id": "p72-2",
      "type": "label",
      "x": 382,
      "y": 292,
      "text": "✗ No effect: bob mass m, small A",
      "color": "#dc2626"
    }
  ]
}
```

---

## 7.3 Analyzing SHM Graphs ($x$, $v$, $a$ vs. $t$)

$$x(t) = A\cos(2\pi f t), \qquad v_{\max} = \omega A, \qquad a_{\max} = \omega^2 A$$

* Velocity is $90^\circ$ ($T/4$) out of phase with position; acceleration is $180^\circ$ (exact inverted mirror image!) of position.

![Synchronized SHM position velocity and acceleration sinusoidal graphs](../images/unit7_shm_kinematics_graphs.png)

---

## Interactive Lab: Harmonic Spring Oscillator

* **Try This:** Quadruple the mass $m$ (keeping $k$ fixed) and verify that the period $T_s = 2\pi\sqrt{m/k}$ exactly **doubles**, while changing amplitude leaves $T_s$ unchanged!

```physics-sim
{
  "scenario": "spring",
  "title": "Unit 7.3 Lab: Simple Harmonic Motion",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "springK": 25,
  "damping": 0.01,
  "showVectors": true
}
```

---

## 7.4 Energy of Simple Harmonic Oscillators

$$E_{\text{total}} = \frac{1}{2} k A^2 = \frac{1}{2} k x^2 + \frac{1}{2} m v^2 = \frac{1}{2} m v_{\max}^2$$

* Total mechanical energy scales with **amplitude squared** ($E \propto A^2$)!
* At $x = \pm A/\sqrt{2}$ ($\approx 0.71A$), kinetic and potential energies are **exactly equal** ($K = U = \frac{1}{2}E_{\text{total}$).

![SHM parabolic kinetic potential and constant total energy versus displacement](../images/unit7_shm_energy_graph.png)

---

## Worked Example: Spring Period & Maximum Speed

> A $0.80\text{ kg}$ block attached to a horizontal spring ($k = 200\text{ N/m}$) oscillates with amplitude $A = 0.15\text{ m}$ on a frictionless surface. Find period $T$ and max speed $v_{\max}$.

1. **Period $T_s$:**
   $$T_s = 2\pi\sqrt{\frac{0.80}{200}} = 2\pi\sqrt{0.0040} \approx 2\pi(0.0632) \approx 0.40\text{ s}$$
2. **Maximum speed via Energy Conservation ($\frac{1}{2}mv_{\max}^2 = \frac{1}{2}kA^2$):**
   $$v_{\max} = A\sqrt{\frac{k}{m}} = (0.15)\sqrt{\frac{200}{0.80}} = (0.15)(15.8) \approx 2.37\text{ m/s}$$

---

## Unit 7 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Thinking a heavier pendulum bob swings faster ($m$ cancels in $T_p = 2\pi\sqrt{L/g}$!).
* Thinking hanging a spring vertically changes its oscillation period (gravity only shifts the **equilibrium position** $y_{\text{eq}} = mg/k$, NOT $T_s$!).
* Thinking acceleration is zero at the turnaround points ($v = 0$ at $x = \pm A$, while $|a|$ is **maximum**!).

### Quick Check
1. If you take both a mass-spring oscillator and a pendulum to the Moon ($g_{\text{Moon}} = g/6$), which period changes?  
   *(Answer: **Only the pendulum** slows down by $\sqrt{6}$; the spring's period is unchanged!)*
2. At $x = A/2$, what fraction of the oscillator's total energy is kinetic?  
   *(Answer: $U = \frac{1}{4}E$, so **$K = 3/4\,E$ (75%)**!)*

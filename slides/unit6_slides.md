# Unit 6: Energy & Momentum of Rotating Systems
## AP Physics 1 — Rolling, Angular Momentum & Orbital Satellites

* **6.1–6.2** Rotational Kinetic Energy & Rotational Work
* **6.3** Angular Momentum ($L = I\omega$, $L = r_\perp mv$) & Angular Impulse
* **6.4** Conservation of Angular Momentum
* **6.5** Rolling Without Slipping (The Great Ramp Race!)
* **6.6** Motion of Orbiting Satellites (Kepler's Laws & Energy)

> **Big Idea:** Rotating systems obey energy and angular momentum conservation — rolling divides energy between translation and spin, while orbits conserve $L = r_\perp mv$ and total mechanical energy.

---

## 6.1–6.2 Rotational Kinetic Energy & Torque Work

$$K_{\text{rot}} = \frac{1}{2} I \omega^2, \qquad W_{\text{rot}} = \tau \Delta\theta = \text{Area under } \tau\text{-}\theta \text{ graph}$$

* Total kinetic energy of a rolling object is the **sum** of translational + rotational parts: $K_{\text{tot} = \frac{1}{2}mv_{\text{cm}^2 + \frac{1}{2}I\omega^2$.

![Rotational work as area under torque versus angular displacement graph](../images/unit6_torque_work_graph.png)

---

## 6.3 Angular Momentum & Angular Impulse

$$L_{\text{rigid}} = I\omega, \qquad L_{\text{point}} = r_\perp m v = r m v \sin\theta$$

$$\Delta L = \tau_{\text{avg}} \Delta t = \text{Area under } \tau\text{-}t \text{ graph}$$

* Even a particle moving in a **straight line** carries angular momentum $L = r_\perp mv$ about an off-line pivot!

![Angular impulse calculated as area under torque versus time curve](../images/unit6_angular_impulse_graph.png)

---

## 6.4 Conservation of Angular Momentum

$$\sum \tau_{\text{ext}} = 0 \implies I_i \omega_i = I_f \omega_f$$

* **Ice Skater Pull-In:** Pulling arms inward decreases $I$, so $\omega$ **increases** proportionally — AND rotational kinetic energy $K = \frac{L^2}{2I}$ **increases** because the skater's muscles do positive internal work!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "t-bef64",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "BEFORE: Arms Out (Large I)",
      "color": "#2563eb"
    },
    {
      "id": "ax-l",
      "type": "line",
      "x1": 165,
      "y1": 55,
      "x2": 165,
      "y2": 225,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "body-l",
      "type": "block",
      "x": 143,
      "y": 115,
      "w": 44,
      "h": 76,
      "color": "#2563eb"
    },
    {
      "id": "arms-l",
      "type": "line",
      "x1": 65,
      "y1": 135,
      "x2": 265,
      "y2": 135,
      "dashed": false,
      "color": "#2563eb"
    },
    {
      "id": "hand-ll",
      "type": "circle",
      "cx": 65,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "hand-lr",
      "type": "circle",
      "cx": 265,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "stat-l1",
      "type": "label",
      "x": 52,
      "y": 258,
      "text": "I_i = 4.5,  ω_i = 2.0 rad/s",
      "color": "#2563eb"
    },
    {
      "id": "stat-l2",
      "type": "label",
      "x": 52,
      "y": 292,
      "text": "L = 9.0   |   K_rot = 9.0 J",
      "color": "#64748b"
    },
    {
      "id": "arrow-mid64",
      "type": "vector",
      "x1": 300,
      "y1": 150,
      "x2": 420,
      "y2": 150,
      "color": "#16a34a"
    },
    {
      "id": "mid-lbl1",
      "type": "label",
      "x": 295,
      "y": 125,
      "text": "Pull Arms In",
      "color": "#16a34a"
    },
    {
      "id": "mid-lbl2",
      "type": "label",
      "x": 302,
      "y": 178,
      "text": "(Στ_ext = 0)",
      "color": "#16a34a"
    },
    {
      "id": "t-aft64",
      "type": "label",
      "x": 465,
      "y": 38,
      "text": "AFTER: Arms In (Small I)",
      "color": "#dc2626"
    },
    {
      "id": "ax-r",
      "type": "line",
      "x1": 565,
      "y1": 55,
      "x2": 565,
      "y2": 225,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "body-r",
      "type": "block",
      "x": 543,
      "y": 115,
      "w": 44,
      "h": 76,
      "color": "#dc2626"
    },
    {
      "id": "hand-rl",
      "type": "circle",
      "cx": 528,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "hand-rr",
      "type": "circle",
      "cx": 602,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "fast-arc",
      "type": "pen",
      "points": [[510, 82], [565, 68], [620, 82]],
      "color": "#dc2626",
      "strokeWidth": 2.8
    },
    {
      "id": "fast-tip",
      "type": "vector",
      "x1": 598,
      "y1": 74,
      "x2": 626,
      "y2": 86,
      "color": "#dc2626"
    },
    {
      "id": "stat-r1",
      "type": "label",
      "x": 418,
      "y": 258,
      "text": "I_f = 1.5, ω_f = 6.0 rad/s (3×!)",
      "color": "#dc2626"
    },
    {
      "id": "stat-r2",
      "type": "label",
      "x": 418,
      "y": 292,
      "text": "L = 9.0 (const) | K_rot = 27 J",
      "color": "#7c3aed"
    }
  ]
}
```

---

## 6.5 Rolling Without Slipping — The Ramp Race!

$$v_{\text{cm}} = R\omega, \qquad mgh = \frac{1}{2}mv^2\left(1 + \frac{I}{mR^2}\right) \implies v = \sqrt{\frac{2gh}{1 + c}}$$

* **Frictionless block** ($c = 0$) wins, followed by **Solid Sphere** ($c = 2/5$), **Solid Disk** ($c = 1/2$), and **Hoop** ($c = 1$) — independent of both mass $M$ and radius $R$!
* Static friction provides the torque to spin the wheel **without dissipating mechanical energy** (the bottom contact point is instantaneously at rest!).

![Rolling race down an incline comparing block sphere disk and hoop](../images/unit6_ramp_race.png)

---

## 6.6 Orbiting Satellites & Kepler's Laws

$$v_{\text{orb}} = \sqrt{\frac{GM}{r}}, \qquad E_{\text{circ}} = K + U_g = -\frac{GMm}{2r}, \qquad v_{\text{esc}} = \sqrt{\frac{2GM}{r}}$$

* **Elliptical Orbits:** Gravity points directly toward the central planet ($\tau = 0$), so angular momentum $L = m r v_\perp$ is conserved — satellites move **fastest at perihelion** (closest) and **slowest at aphelion** (farthest)!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "orbit-top",
      "type": "pen",
      "points": [[120, 175], [150, 95], [240, 58], [360, 48], [480, 58], [570, 95], [600, 175]],
      "color": "#7c3aed",
      "strokeWidth": 2.4
    },
    {
      "id": "orbit-bot",
      "type": "pen",
      "points": [[120, 175], [150, 255], [240, 292], [360, 302], [480, 292], [570, 255], [600, 175]],
      "color": "#7c3aed",
      "strokeWidth": 2.4
    },
    {
      "id": "planet-m",
      "type": "circle",
      "cx": 250,
      "cy": 175,
      "r": 32,
      "color": "#d97706",
      "label": "Planet M"
    },
    {
      "id": "sat-peri",
      "type": "circle",
      "cx": 120,
      "cy": 175,
      "r": 11,
      "color": "#dc2626"
    },
    {
      "id": "v-peri",
      "type": "vector",
      "x1": 120,
      "y1": 164,
      "x2": 120,
      "y2": 58,
      "color": "#dc2626"
    },
    {
      "id": "lbl-vp",
      "type": "label",
      "x": 18,
      "y": 95,
      "text": "v₁ (FAST!)",
      "color": "#dc2626"
    },
    {
      "id": "fg-peri",
      "type": "vector",
      "x1": 131,
      "y1": 175,
      "x2": 208,
      "y2": 175,
      "color": "#2563eb"
    },
    {
      "id": "lbl-fgp",
      "type": "label",
      "x": 140,
      "y": 158,
      "text": "F_g (τ=0)",
      "color": "#2563eb"
    },
    {
      "id": "lbl-peri",
      "type": "label",
      "x": 22,
      "y": 230,
      "text": "Perihelion (small r₁)",
      "color": "#dc2626"
    },
    {
      "id": "lbl-peri2",
      "type": "label",
      "x": 22,
      "y": 252,
      "text": "Max K, Min U_g",
      "color": "#64748b"
    },
    {
      "id": "sat-aph",
      "type": "circle",
      "cx": 600,
      "cy": 175,
      "r": 11,
      "color": "#0d9488"
    },
    {
      "id": "v-aph",
      "type": "vector",
      "x1": 600,
      "y1": 186,
      "x2": 600,
      "y2": 244,
      "color": "#0d9488",
      "label": "v₂ (slow)"
    },
    {
      "id": "fg-aph",
      "type": "vector",
      "x1": 589,
      "y1": 175,
      "x2": 515,
      "y2": 175,
      "color": "#2563eb"
    },
    {
      "id": "r2-line",
      "type": "line",
      "x1": 282,
      "y1": 175,
      "x2": 589,
      "y2": 175,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-r2",
      "type": "label",
      "x": 408,
      "y": 165,
      "text": "large r₂",
      "color": "#64748b"
    },
    {
      "id": "lbl-aph",
      "type": "label",
      "x": 455,
      "y": 38,
      "text": "Aphelion: Min K, Max U_g",
      "color": "#0d9488"
    },
    {
      "id": "foot-66",
      "type": "label",
      "x": 160,
      "y": 328,
      "text": "Both E = K + U_g and L = r₁mv₁ = r₂mv₂ stay constant!",
      "color": "#7c3aed"
    }
  ]
}
```

---

## Worked Example: Playground Merry-Go-Round Catch

> A child ($m = 30\text{ kg}$) runs tangentially at $v = 4.0\text{ m/s}$ and jumps onto the rim of a stationary merry-go-round disk ($I_d = 180\text{ kg}\cdot\text{m}^2$, $R = 2.0\text{ m}$). Find final angular speed $\omega_f$.

1. **Initial angular momentum (child about center pivot):**
   $$L_i = m v R = (30)(4.0)(2.0) = 240\text{ kg}\cdot\text{m}^2/\text{s}$$
2. **Final rotational inertia (disk + child at rim):**
   $$I_f = I_d + m R^2 = 180 + (30)(2.0)^2 = 300\text{ kg}\cdot\text{m}^2$$
3. **Conserve $L$ ($\tau_{\text{ext}} = 0$ at frictionless axle):**
   $$\omega_f = \frac{L_i}{I_f} = \frac{240}{300} = 0.80\text{ rad/s}$$

---

## Unit 6 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Thinking **kinetic energy** is conserved when a skater pulls in her arms (NO — $K_{\text{rot}} = L^2/(2I)$ increases via internal muscular work!) or when clay sticks to a spinning disk (NO — inelastic collision loses $K$!).
* Claiming static friction does negative work during pure rolling without slipping (NO — contact point has zero instantaneous velocity!).
* Thinking higher circular orbits move faster (NO — $v = \sqrt{GM/r}$ is **slower** at larger $r$, even though total energy $E = -GMm/(2r)$ is higher!).

### Quick Check
1. A solid sphere and a hollow hoop of different masses roll down the same ramp from rest. Which reaches the bottom first?  
   *(Answer: **The solid sphere** — smaller shape factor $c = 2/5 < 1$, regardless of mass or radius!)*
2. Does a planet in an elliptical orbit conserve linear momentum or angular momentum?  
   *(Answer: **Angular momentum** about the star is conserved ($\tau = 0$), NOT linear momentum since gravity changes $\vec{v}$!)*

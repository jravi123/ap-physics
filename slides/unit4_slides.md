# Unit 4: Linear Momentum
## AP Physics 1 — Impulse, Conservation & Collisions

* **4.1** Linear Momentum ($\vec{p} = m\vec{v}$)
* **4.2** Impulse–Momentum Theorem ($\vec{J} = \vec{F}_{\text{avg}}\Delta t = \Delta\vec{p}$)
* **4.3** Conservation of Linear Momentum & Center-of-Mass Velocity
* **4.4** Elastic, Inelastic & Perfectly Inelastic Collisions

> **Big Idea:** Momentum is a **vector** conserved in **every** isolated collision (elastic or inelastic!) — while kinetic energy is conserved **only** in elastic collisions.

---

## 4.1 Linear Momentum

$$\vec{p} = m\vec{v} \quad (\text{units: kg}\cdot\text{m/s})$$

* Momentum is a **vector** — sign matters! Rebounding off a wall ($+v \to -v$) causes a momentum change of $\Delta p = -2mv$ (twice as big as sticking!).
* Newton's 2nd Law in momentum form: $\sum\vec{F} = \frac{\Delta \vec{p}}{\Delta t}$.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "t-scale",
      "type": "label",
      "x": 35,
      "y": 36,
      "text": "Same Momentum p = +12 kg·m/s (Different m and v)",
      "color": "#2563eb"
    },
    {
      "id": "light-obj",
      "type": "circle",
      "cx": 85,
      "cy": 95,
      "r": 18,
      "color": "#2563eb",
      "label": "1 kg"
    },
    {
      "id": "v-fast",
      "type": "vector",
      "x1": 103,
      "y1": 95,
      "x2": 295,
      "y2": 95,
      "color": "#0d9488",
      "label": "v = 12 m/s → p = 12"
    },
    {
      "id": "heavy-obj",
      "type": "block",
      "x": 395,
      "y": 65,
      "w": 92,
      "h": 60,
      "color": "#7c3aed",
      "label": "4 kg"
    },
    {
      "id": "v-slow",
      "type": "vector",
      "x1": 487,
      "y1": 95,
      "x2": 555,
      "y2": 95,
      "color": "#0d9488",
      "label": "v = 3 m/s → p = 12"
    },
    {
      "id": "sep-41",
      "type": "line",
      "x1": 30,
      "y1": 158,
      "x2": 690,
      "y2": 158,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "div-41",
      "type": "line",
      "x1": 360,
      "y1": 158,
      "x2": 360,
      "y2": 325,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-coll",
      "type": "label",
      "x": 40,
      "y": 188,
      "text": "Collision (Brief Huge Internal Force)",
      "color": "#dc2626"
    },
    {
      "id": "c-a",
      "type": "block",
      "x": 55,
      "y": 230,
      "w": 64,
      "h": 48,
      "color": "#2563eb",
      "label": "A"
    },
    {
      "id": "c-pa",
      "type": "vector",
      "x1": 119,
      "y1": 254,
      "x2": 185,
      "y2": 254,
      "color": "#2563eb",
      "label": "p_A"
    },
    {
      "id": "c-b",
      "type": "block",
      "x": 255,
      "y": 230,
      "w": 64,
      "h": 48,
      "color": "#dc2626",
      "label": "B"
    },
    {
      "id": "c-pb",
      "type": "vector",
      "x1": 255,
      "y1": 254,
      "x2": 195,
      "y2": 254,
      "color": "#dc2626"
    },
    {
      "id": "c-pb-lbl",
      "type": "label",
      "x": 205,
      "y": 298,
      "text": "p_B",
      "color": "#dc2626"
    },
    {
      "id": "t-exp",
      "type": "label",
      "x": 388,
      "y": 188,
      "text": "Explosion (Driven Apart from Rest)",
      "color": "#d97706"
    },
    {
      "id": "e-a",
      "type": "block",
      "x": 450,
      "y": 230,
      "w": 58,
      "h": 48,
      "color": "#2563eb",
      "label": "m₁"
    },
    {
      "id": "e-sp",
      "type": "spring",
      "x1": 508,
      "y1": 254,
      "x2": 568,
      "y2": 254,
      "coils": 6,
      "color": "#d97706"
    },
    {
      "id": "e-b",
      "type": "block",
      "x": 568,
      "y": 230,
      "w": 58,
      "h": 48,
      "color": "#0d9488",
      "label": "m₂"
    },
    {
      "id": "e-p1",
      "type": "vector",
      "x1": 450,
      "y1": 254,
      "x2": 380,
      "y2": 254,
      "color": "#2563eb"
    },
    {
      "id": "e-p1-lbl",
      "type": "label",
      "x": 385,
      "y": 298,
      "text": "-p",
      "color": "#2563eb"
    },
    {
      "id": "e-p2",
      "type": "vector",
      "x1": 626,
      "y1": 254,
      "x2": 696,
      "y2": 254,
      "color": "#0d9488",
      "label": "+p"
    }
  ]
}
```

---

## 4.2 Impulse & Force–Time Graphs

$$\vec{J} = \vec{F}_{\text{avg}} \Delta t = \text{Area under } F\text{-}t \text{ graph} = \Delta \vec{p}$$

* **Airbags & Crumple Zones:** For a fixed $\Delta p$ (same stopping crash), extending collision time $\Delta t$ dramatically lowers the peak impact force $F_{\text{avg}$!

![Impulse as area under force versus time curve comparing hard and cushioned impacts](../images/unit4_impulse_force_time.png)

---

## 4.3 Conservation of Linear Momentum

$$\sum \vec{F}_{\text{ext}} = 0 \implies \vec{p}_i = \vec{p}_f \quad \text{and} \quad \vec{v}_{\text{cm}} = \text{constant}$$

* Applies in **1D and 2D** independently along $x$ and $y$ axes, as well as to **explosions / recoil** ($0 = m_1 v_1 + m_2 v_2$).
* Test collisions below and confirm total momentum stays constant before and after impact!

```physics-sim
{
  "scenario": "action-reaction",
  "title": "Unit 4.3 Lab: Momentum Conservation",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "mass2": 4,
  "showVectors": true
}
```

---

## 4.4 Elastic vs. Inelastic Collisions

| Collision Type | Momentum Conserved? | Kinetic Energy Conserved? | Hallmarks |
| :--- | :---: | :---: | :--- |
| **Elastic** | Yes | **Yes** ($K_i = K_f$) | Bouncy; relative speed preserved |
| **Inelastic** | Yes | **No** ($K_f < K_i$) | Heat, sound, deformation |
| **Perfectly Inelastic** | Yes | **No** (max $K$ lost) | Objects **stick together** ($v_f$ shared) |

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "t-b44",
      "type": "label",
      "x": 35,
      "y": 38,
      "text": "BEFORE: p_i = 12 kg·m/s   |   K_i = 36 J",
      "color": "#2563eb"
    },
    {
      "id": "track-b",
      "type": "line",
      "x1": 50,
      "y1": 135,
      "x2": 670,
      "y2": 135,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "m1-b",
      "type": "block",
      "x": 90,
      "y": 75,
      "w": 84,
      "h": 60,
      "color": "#2563eb",
      "label": "2.0 kg"
    },
    {
      "id": "v1-b",
      "type": "vector",
      "x1": 174,
      "y1": 105,
      "x2": 330,
      "y2": 105,
      "color": "#16a34a",
      "label": "v₁ᵢ = 6.0 m/s"
    },
    {
      "id": "m2-b",
      "type": "block",
      "x": 450,
      "y": 65,
      "w": 115,
      "h": 70,
      "color": "#0d9488",
      "label": "4.0 kg (v = 0)"
    },
    {
      "id": "sep-44",
      "type": "line",
      "x1": 30,
      "y1": 168,
      "x2": 690,
      "y2": 168,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-a44",
      "type": "label",
      "x": 35,
      "y": 200,
      "text": "AFTER (Stuck Together): p_f = 12 kg·m/s   |   K_f = 12 J  (ΔK = -24 J)",
      "color": "#dc2626"
    },
    {
      "id": "track-a",
      "type": "line",
      "x1": 50,
      "y1": 295,
      "x2": 670,
      "y2": 295,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "m12-a",
      "type": "block",
      "x": 260,
      "y": 225,
      "w": 170,
      "h": 70,
      "color": "#7c3aed",
      "label": "m₁ + m₂ = 6.0 kg"
    },
    {
      "id": "vf-a",
      "type": "vector",
      "x1": 430,
      "y1": 260,
      "x2": 530,
      "y2": 260,
      "color": "#d97706",
      "label": "v_f = 2.0 m/s"
    }
  ]
}
```

---

## Worked Example: Ballistic Pendulum (Two-Stage Classic!)

> A $0.020\text{ kg}$ dart at $v_0 = 50\text{ m/s}$ embeds into a hanging $0.48\text{ kg}$ wooden block. Find the speed just after impact and the maximum rise height $h$ ($g = 10\text{ m/s}^2$).

1. **Stage 1 — Perfectly Inelastic Collision (Momentum ONLY, NOT Energy!):**
   $$(0.020)(50) = (0.020 + 0.48) v_f \implies 1.0 = 0.50 v_f \implies v_f = 2.0\text{ m/s}$$
2. **Stage 2 — Swing Upward (Mechanical Energy Conserved!):**
   $$\frac{1}{2} M v_f^2 = M g h \implies h = \frac{v_f^2}{2g} = \frac{4.0}{20} = 0.20\text{ m}$$
3. **AP Trap Alert:** You **cannot** equate $\frac{1}{2}mv_0^2 = (m+M)gh$ directly because $96\%$ of kinetic energy turned into heat during impact!

---

## Unit 4 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Dropping negative signs for opposite-direction velocities when summing $\vec{p}_i = m_1 v_1 + m_2 v_2$.
* Assuming kinetic energy is conserved in a collision where objects stick together (or bounce off a soft bumper!).
* Forgetting that **center-of-mass velocity $\vec{v}_{\text{cm}}$ never changes** during an isolated collision or explosion.

### Quick Check
1. A rubber ball bounces back off a wall while an identical clay ball sticks. Which receives the larger impulse?  
   *(Answer: **The bouncing rubber ball** — $|\Delta p| = 2mv$ vs. $mv$!)*
2. In an isolated 2-cart collision, what happens to the total kinetic energy if they lock together?  
   *(Answer: **Decreases** — converted to thermal/sound energy, while total momentum is unchanged.)*

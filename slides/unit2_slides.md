# Unit 2: Force & Translational Dynamics
## AP Physics 1 — Newton's Laws, Friction, Springs & Circular Motion

* **2.1–2.2** Systems, Center of Mass & Free-Body Diagrams (FBDs)
* **2.3–2.5** Newton's 3rd, 1st & 2nd Laws
* **2.6** Universal Gravitation ($1/r^2$)
* **2.7–2.8** Static/Kinetic Friction & Hooke's Law Springs
* **2.9** Uniform Circular Motion & Centripetal Force

> **Big Idea:** Every acceleration is caused by the **net external force** $\sum\vec{F}$ on a chosen system — always start by drawing a clean Free-Body Diagram.

---

## 2.1 Systems & Center of Mass

$$x_{\text{cm}} = \frac{\sum m_i x_i}{\sum m_i}$$

* **Internal forces** between objects inside a chosen system cancel in Newton's 3rd Law pairs and do **not** accelerate the system's center of mass.
* Choose the **multi-object system** first to find common acceleration $a$, then isolate a **single object** to find internal tension or normal force.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 300,
  "showGrid": true,
  "elements": [
    {
      "id": "sys-top",
      "type": "line",
      "x1": 70,
      "y1": 55,
      "x2": 650,
      "y2": 55,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "sys-bot",
      "type": "line",
      "x1": 70,
      "y1": 235,
      "x2": 650,
      "y2": 235,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "sys-left",
      "type": "line",
      "x1": 70,
      "y1": 55,
      "x2": 70,
      "y2": 235,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "sys-right",
      "type": "line",
      "x1": 650,
      "y1": 55,
      "x2": 650,
      "y2": 235,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "sys-lbl",
      "type": "label",
      "x": 85,
      "y": 44,
      "text": "Chosen System Boundary (internal forces cancel in pairs)",
      "color": "#7c3aed"
    },
    {
      "id": "env-lbl",
      "type": "label",
      "x": 235,
      "y": 278,
      "text": "Environment (outside dashed boundary)",
      "color": "#64748b"
    },
    {
      "id": "rod-axis",
      "type": "line",
      "x1": 160,
      "y1": 160,
      "x2": 560,
      "y2": 160,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "mass1",
      "type": "circle",
      "cx": 160,
      "cy": 160,
      "r": 24,
      "color": "#2563eb",
      "label": "m₁ = 2.0 kg"
    },
    {
      "id": "mass2",
      "type": "circle",
      "cx": 560,
      "cy": 160,
      "r": 38,
      "color": "#0d9488",
      "label": "m₂ = 6.0 kg"
    },
    {
      "id": "cm-dot",
      "type": "circle",
      "cx": 460,
      "cy": 160,
      "r": 10,
      "color": "#d97706"
    },
    {
      "id": "cm-arrow",
      "type": "vector",
      "x1": 460,
      "y1": 100,
      "x2": 460,
      "y2": 146,
      "color": "#d97706"
    },
    {
      "id": "cm-lbl",
      "type": "label",
      "x": 388,
      "y": 90,
      "text": "x_cm = 3.0 m",
      "color": "#d97706"
    },
    {
      "id": "x0-lbl",
      "type": "label",
      "x": 135,
      "y": 218,
      "text": "x = 0 m",
      "color": "#2563eb"
    },
    {
      "id": "x4-lbl",
      "type": "label",
      "x": 530,
      "y": 218,
      "text": "x = 4.0 m",
      "color": "#0d9488"
    }
  ]
}
```

---

## 2.2 Free-Body Diagrams (FBDs)

* Draw **only forces acting ON the object**, starting from its center of mass.
* **Never** draw velocity, acceleration, $ma$, or "centripetal force" as separate arrows on an FBD!
* On an incline of angle $\theta$, resolve weight into $mg\sin\theta$ (down slope) and $mg\cos\theta$ (into slope).

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 300,
  "showGrid": true,
  "elements": [
    {
      "id": "fbd-surface",
      "type": "line",
      "x1": 100,
      "y1": 210,
      "x2": 620,
      "y2": 210,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fbd-dot",
      "type": "circle",
      "cx": 360,
      "cy": 160,
      "r": 22,
      "color": "#334155",
      "label": "m"
    },
    {
      "id": "fbd-fg",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 360,
      "y2": 270,
      "color": "#2563eb",
      "label": "Fg"
    },
    {
      "id": "fbd-fn",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 360,
      "y2": 50,
      "color": "#16a34a",
      "label": "FN"
    },
    {
      "id": "fbd-ft",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 480,
      "y2": 160,
      "color": "#dc2626",
      "label": "F_app"
    }
  ]
}
```

---

## 2.3 Newton's Third Law (Action–Reaction Pairs)

$$\vec{F}_{A \text{ on } B} = -\vec{F}_{B \text{ on } A}$$

* Action–reaction forces are **always equal in magnitude, opposite in direction**, same force type, and act on **two different objects** (so they never cancel on a single FBD!).
* Explore pushing unequal carts below — equal forces yield larger acceleration for the lighter cart ($a = F/m$).

```physics-sim
{
  "scenario": "action-reaction",
  "title": "Unit 2.3 Lab: Newton's Third Law Carts",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "mass2": 6,
  "showVectors": true
}
```

---

## 2.4–2.5 Newton's First & Second Laws

$$\vec{a}_{\text{sys}} = \frac{\sum \vec{F}_{\text{ext}}}{m_{\text{sys}}}$$

* **Equilibrium ($\sum\vec{F} = 0$):** Velocity is constant — either at rest **or** moving at steady speed in a straight line!
* Resolve forces along perpendicular axes ($x$ along acceleration, $y$ perpendicular) before writing $\sum F_x = ma_x$ and $\sum F_y = 0$.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "table-top",
      "type": "line",
      "x1": 60,
      "y1": 160,
      "x2": 480,
      "y2": 160,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "table-edge",
      "type": "line",
      "x1": 480,
      "y1": 160,
      "x2": 480,
      "y2": 325,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "pulley-25",
      "type": "circle",
      "cx": 495,
      "cy": 145,
      "r": 20,
      "color": "#64748b"
    },
    {
      "id": "blk-a",
      "type": "block",
      "x": 180,
      "y": 90,
      "w": 110,
      "h": 70,
      "color": "#2563eb",
      "label": "m_A = 3 kg"
    },
    {
      "id": "rope-h",
      "type": "line",
      "x1": 290,
      "y1": 125,
      "x2": 495,
      "y2": 125,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "rope-v",
      "type": "line",
      "x1": 515,
      "y1": 145,
      "x2": 515,
      "y2": 205,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "blk-b",
      "type": "block",
      "x": 467,
      "y": 205,
      "w": 96,
      "h": 60,
      "color": "#0d9488",
      "label": "m_B = 2 kg"
    },
    {
      "id": "fn-a",
      "type": "vector",
      "x1": 235,
      "y1": 90,
      "x2": 235,
      "y2": 30,
      "color": "#16a34a",
      "label": "F_N"
    },
    {
      "id": "fg-a",
      "type": "vector",
      "x1": 235,
      "y1": 160,
      "x2": 235,
      "y2": 225,
      "color": "#2563eb",
      "label": "m_A g"
    },
    {
      "id": "t-a",
      "type": "vector",
      "x1": 290,
      "y1": 125,
      "x2": 395,
      "y2": 125,
      "color": "#d97706",
      "label": "T (internal)"
    },
    {
      "id": "t-b",
      "type": "vector",
      "x1": 515,
      "y1": 205,
      "x2": 515,
      "y2": 150,
      "color": "#d97706"
    },
    {
      "id": "tb-lbl",
      "type": "label",
      "x": 528,
      "y": 182,
      "text": "T",
      "color": "#d97706"
    },
    {
      "id": "fg-b",
      "type": "vector",
      "x1": 515,
      "y1": 265,
      "x2": 515,
      "y2": 332,
      "color": "#dc2626",
      "label": "m_B g = 19.6 N"
    },
    {
      "id": "acc-sys",
      "type": "vector",
      "x1": 330,
      "y1": 52,
      "x2": 465,
      "y2": 52,
      "color": "#7c3aed",
      "label": "a_sys = 3.92 m/s²"
    },
    {
      "id": "note-25",
      "type": "label",
      "x": 75,
      "y": 285,
      "text": "Frictionless Table: Driving Force = m_B g",
      "color": "#64748b"
    }
  ]
}
```

---

## 2.6 Universal Gravitation & Gravitational Field

$$F_g = G \frac{m_1 m_2}{r^2}, \qquad g = G \frac{M}{r^2}$$

* Weight decreases as the **inverse square** of center-to-center distance $r$: doubling $r$ reduces $F_g$ to $1/4$.
* Remember $r = R_{\text{planet}} + h$ (measured from planet **center**, not surface!).

![Universal gravitational force inverse square decay curve](../images/unit2_gravity_inverse_square.png)

---

## 2.7 Static vs. Kinetic Friction

$$f_s \le \mu_s F_N \quad (\text{static adjusts!}), \qquad f_k = \mu_k F_N \quad (\text{constant sliding})$$

* Static friction matches the applied push up to its peak $f_{s,\max} = \mu_s F_N$, then drops to the lower plateau $f_k = \mu_k F_N$ once sliding begins ($\mu_s > \mu_k$).

![Static friction ramp up to breakaway threshold and kinetic friction plateau](../images/unit2_friction_graph.png)

---

## 2.8 Ideal Springs & Hooke's Law

$$\vec{F}_s = -k\Delta\vec{x}$$

* Spring force is a **linear restoring force** proportional to displacement $\Delta x$ from equilibrium.
* The **slope** of a $|F_s|$ vs. $|\Delta x|$ graph is the spring constant $k$ (in $\text{N/m}$), and the **area** is stored elastic potential energy $U_s = \frac{1}{2}k(\Delta x)^2$.

![Hookes law force versus stretch slope k and elastic energy area](../images/unit2_hookes_law_graph.png)

---

## 2.9 Uniform Circular Motion

$$a_c = \frac{v^2}{r}, \qquad \sum F_{\text{radial}} = m\frac{v^2}{r}$$

* Centripetal force is **not a new force** — it is the **net inward component** of real forces (tension, gravity, static friction, normal force).
* At the top of a vertical loop, both $F_g$ and $F_N$ point downward toward the center: $F_N + mg = mv^2/r$ (minimum speed when $F_N \to 0$ is $v_{\min} = \sqrt{gr}$).

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 360,
  "showGrid": true,
  "elements": [
    {
      "id": "loop-track",
      "type": "circle",
      "cx": 230,
      "cy": 180,
      "r": 120,
      "color": "#64748b"
    },
    {
      "id": "rad-line",
      "type": "line",
      "x1": 230,
      "y1": 180,
      "x2": 110,
      "y2": 180,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "rad-lbl",
      "type": "label",
      "x": 160,
      "y": 172,
      "text": "r",
      "color": "#64748b"
    },
    {
      "id": "top-car",
      "type": "circle",
      "cx": 230,
      "cy": 60,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "top-v",
      "type": "vector",
      "x1": 242,
      "y1": 60,
      "x2": 330,
      "y2": 60,
      "color": "#0d9488",
      "label": "v (tangent)"
    },
    {
      "id": "top-fg",
      "type": "vector",
      "x1": 222,
      "y1": 72,
      "x2": 222,
      "y2": 135,
      "color": "#2563eb"
    },
    {
      "id": "top-fn",
      "type": "vector",
      "x1": 238,
      "y1": 72,
      "x2": 238,
      "y2": 115,
      "color": "#16a34a"
    },
    {
      "id": "top-lbl",
      "type": "label",
      "x": 248,
      "y": 110,
      "text": "F_g + F_N (inward)",
      "color": "#2563eb"
    },
    {
      "id": "bot-car",
      "type": "circle",
      "cx": 230,
      "cy": 300,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "bot-v",
      "type": "vector",
      "x1": 218,
      "y1": 300,
      "x2": 120,
      "y2": 300,
      "color": "#0d9488"
    },
    {
      "id": "bot-v-lbl",
      "type": "label",
      "x": 100,
      "y": 325,
      "text": "v (tangent)",
      "color": "#0d9488"
    },
    {
      "id": "bot-fn",
      "type": "vector",
      "x1": 230,
      "y1": 288,
      "x2": 230,
      "y2": 195,
      "color": "#16a34a",
      "label": "F_N (large!)"
    },
    {
      "id": "bot-fg",
      "type": "vector",
      "x1": 230,
      "y1": 312,
      "x2": 230,
      "y2": 352,
      "color": "#2563eb",
      "label": "F_g"
    },
    {
      "id": "card-top",
      "type": "block",
      "x": 405,
      "y": 55,
      "w": 295,
      "h": 98,
      "color": "#2563eb",
      "label": "Top: F_g + F_N = mv²/r"
    },
    {
      "id": "top-min",
      "type": "label",
      "x": 428,
      "y": 138,
      "text": "Min speed (F_N=0): v = √(gr)",
      "color": "#dc2626"
    },
    {
      "id": "card-bot",
      "type": "block",
      "x": 405,
      "y": 210,
      "w": 295,
      "h": 98,
      "color": "#16a34a",
      "label": "Bottom: F_N - F_g = mv²/r"
    },
    {
      "id": "bot-note",
      "type": "label",
      "x": 438,
      "y": 292,
      "text": "Net inward: a_c = v²/r ↑",
      "color": "#16a34a"
    }
  ]
}
```

---

## Worked Example: Modified Atwood Machine

> A $6\text{ kg}$ block rests on a frictionless table connected by a light string over a frictionless pulley to a hanging $4\text{ kg}$ mass ($g = 10\text{ m/s}^2$). Find acceleration $a$ and string tension $T$.

1. **System ($6\text{ kg} + 4\text{ kg} = 10\text{ kg}$):** Only the hanging weight drives the system:
   $$a = \frac{F_{\text{ext}}}{m_{\text{total}}} = \frac{(4)(10)}{6 + 4} = 4.0\text{ m/s}^2$$
2. **Isolate the $6\text{ kg}$ table block:** Only tension pulls it horizontally:
   $$T = m_1 a = (6\text{ kg})(4.0\text{ m/s}^2) = 24\text{ N}$$
3. **Sanity Check:** $T = 24\text{ N} < m_2 g = 40\text{ N}$, so the hanging block indeed accelerates downward!

---

## Unit 2 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Setting $F_N = mg$ automatically — on an incline $F_N = mg\cos\theta$, and in an accelerating elevator $F_N = m(g \pm a)$!
* Labeling a separate "centripetal force" arrow on a Free-Body Diagram (loses AP rubric points!).
* Forgetting that **static friction** equals the applied force (not $\mu_s F_N$) when an object stays stationary.

### Quick Check
1. A heavy truck collides head-on with a tiny mosquito. Which experiences the greater force?  
   *(Answer: **Equal force** by Newton's 3rd Law — the mosquito simply has far greater acceleration!)*
2. What provides the centripetal force for a car turning on a flat unbanked road?  
   *(Answer: **Static friction** directed radially inward toward the curve center.)*

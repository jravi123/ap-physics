# Unit 5: Torque & Rotational Dynamics
## AP Physics 1 — Spinning Motion, Lever Arms & Rotational Inertia

* **5.1** Rotational Kinematics ($\theta, \omega, \alpha$)
* **5.2** Connecting Linear & Rotational Quantities ($v = r\omega, a_t = r\alpha$)
* **5.3** Torque ($\tau = r F \sin\theta = r_\perp F$)
* **5.4** Rotational Inertia ($I = \sum m_i r_i^2$) & Parallel Axis Theorem
* **5.5–5.6** Rotational Equilibrium & Newton's 2nd Law ($\sum\tau = I\alpha$)

> **Big Idea:** Every translational law has an exact rotational twin: $x\leftrightarrow\theta$, $v\leftrightarrow\omega$, $a\leftrightarrow\alpha$, $m\leftrightarrow I$, and $F\leftrightarrow\tau$.

---

## 5.1–5.2 Rotational Kinematics & Tangential Bridge

$$\omega = \omega_0 + \alpha t, \qquad \Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha\Delta\theta$$

$$s = r\theta, \qquad v_t = r\omega, \qquad a_t = r\alpha, \qquad a_c = r\omega^2$$

* All points on a rigid spinning disk share the **same** $\omega$ and $\alpha$, while outer points have **larger** linear speed $v = r\omega$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "wheel-52",
      "type": "circle",
      "cx": 215,
      "cy": 175,
      "r": 122,
      "color": "#64748b"
    },
    {
      "id": "inner-ring",
      "type": "circle",
      "cx": 215,
      "cy": 175,
      "r": 60,
      "color": "#0d9488"
    },
    {
      "id": "spoke-r",
      "type": "line",
      "x1": 215,
      "y1": 175,
      "x2": 337,
      "y2": 175,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "pt-inner",
      "type": "circle",
      "cx": 275,
      "cy": 175,
      "r": 7,
      "color": "#0d9488"
    },
    {
      "id": "v-inner",
      "type": "vector",
      "x1": 275,
      "y1": 175,
      "x2": 275,
      "y2": 125,
      "color": "#0d9488"
    },
    {
      "id": "lbl-v1",
      "type": "label",
      "x": 182,
      "y": 152,
      "text": "v₁ = ½Rω",
      "color": "#0d9488"
    },
    {
      "id": "pt-rim52",
      "type": "circle",
      "cx": 337,
      "cy": 175,
      "r": 8,
      "color": "#2563eb"
    },
    {
      "id": "v-rim",
      "type": "vector",
      "x1": 337,
      "y1": 175,
      "x2": 337,
      "y2": 75,
      "color": "#2563eb",
      "label": "v₂ = Rω (2× faster!)"
    },
    {
      "id": "pt-top52",
      "type": "circle",
      "cx": 215,
      "cy": 53,
      "r": 8,
      "color": "#dc2626"
    },
    {
      "id": "at-vec",
      "type": "vector",
      "x1": 215,
      "y1": 53,
      "x2": 115,
      "y2": 53,
      "color": "#d97706"
    },
    {
      "id": "lbl-at",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "a_T = Rα (tangent)",
      "color": "#d97706"
    },
    {
      "id": "ac-vec",
      "type": "vector",
      "x1": 215,
      "y1": 53,
      "x2": 215,
      "y2": 120,
      "color": "#dc2626",
      "label": "a_c = Rω²"
    },
    {
      "id": "card-52",
      "type": "block",
      "x": 430,
      "y": 175,
      "w": 272,
      "h": 130,
      "color": "#7c3aed"
    },
    {
      "id": "n52-1",
      "type": "label",
      "x": 448,
      "y": 212,
      "text": "Same ω, Same α everywhere",
      "color": "#7c3aed"
    },
    {
      "id": "n52-2",
      "type": "label",
      "x": 448,
      "y": 248,
      "text": "Double r ⇒ Double v & a_T",
      "color": "#2563eb"
    },
    {
      "id": "n52-3",
      "type": "label",
      "x": 448,
      "y": 284,
      "text": "Total a = √(a_T² + a_c²)",
      "color": "#dc2626"
    }
  ]
}
```

---

## 5.3 Torque & Lever Arm

$$\tau = r F \sin\theta = r_\perp F$$

* **Sign convention:** Counterclockwise (CCW) $= +$, Clockwise (CW) $= -$.
* Maximum torque occurs when force is applied **perpendicular** ($\theta = 90^\circ$) and as **far** from the pivot as possible; any force pointing **through the pivot** produces $\tau = 0$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "beam-53",
      "type": "block",
      "x": 140,
      "y": 175,
      "w": 360,
      "h": 28,
      "color": "#64748b",
      "label": "Rigid Beam / Wrench"
    },
    {
      "id": "pivot-53",
      "type": "circle",
      "cx": 155,
      "cy": 189,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "lbl-piv",
      "type": "label",
      "x": 115,
      "y": 232,
      "text": "Pivot Axis",
      "color": "#d97706"
    },
    {
      "id": "r-vec",
      "type": "vector",
      "x1": 155,
      "y1": 218,
      "x2": 465,
      "y2": 218,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-r53",
      "type": "label",
      "x": 275,
      "y": 242,
      "text": "r (distance from pivot)",
      "color": "#7c3aed"
    },
    {
      "id": "f-app53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 585,
      "y2": 65,
      "color": "#dc2626",
      "label": "F (at angle θ)"
    },
    {
      "id": "f-perp53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 465,
      "y2": 65,
      "color": "#16a34a"
    },
    {
      "id": "lbl-fperp53",
      "type": "label",
      "x": 205,
      "y": 106,
      "text": "F_⊥ = F sinθ (causes CCW τ)",
      "color": "#16a34a"
    },
    {
      "id": "f-par53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 585,
      "y2": 175,
      "color": "#64748b",
      "label": "F_∥ (τ = 0)"
    },
    {
      "id": "loa-line",
      "type": "line",
      "x1": 285,
      "y1": 340,
      "x2": 585,
      "y2": 65,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "r-perp-line",
      "type": "line",
      "x1": 155,
      "y1": 189,
      "x2": 291,
      "y2": 334,
      "dashed": true,
      "color": "#2563eb"
    },
    {
      "id": "lbl-rperp",
      "type": "label",
      "x": 30,
      "y": 318,
      "text": "Lever Arm r_⊥ = r sinθ (⊥ to line of action)",
      "color": "#2563eb"
    }
  ]
}
```

---

## 5.4 Rotational Inertia ($I$)

$$I = \sum m_i r_i^2, \qquad I = I_{\text{cm}} + M d^2 \; (\text{Parallel Axis Theorem})$$

* Rotational inertia depends on **mass distribution**, especially **distance squared** ($r^2$) from the axis of rotation!
* For equal $M$ and $R$: **Hoop ($MR^2$)** $>$ **Solid Disk ($\frac{1}{2}MR^2$)** $>$ **Solid Sphere ($\frac{2}{5}MR^2$)**.

![Rotational inertia formulas comparing hoop disk sphere and rod](../images/unit5_rotational_inertia.png)

---

## 5.5 Static Rotational Equilibrium

$$\sum F_x = 0, \qquad \sum F_y = 0, \qquad \sum \tau = 0$$

* **Pro Tip:** Place your chosen pivot axis right at an **unknown hinge or support force** — its lever arm becomes $r = 0$, instantly eliminating it from the torque equation!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "ground-55",
      "type": "line",
      "x1": 60,
      "y1": 275,
      "x2": 660,
      "y2": 275,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fulc-l",
      "type": "line",
      "x1": 380,
      "y1": 185,
      "x2": 345,
      "y2": 275,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "fulc-r",
      "type": "line",
      "x1": 380,
      "y1": 185,
      "x2": 415,
      "y2": 275,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "plank-55",
      "type": "block",
      "x": 100,
      "y": 165,
      "w": 520,
      "h": 20,
      "color": "#64748b"
    },
    {
      "id": "child1",
      "type": "block",
      "x": 115,
      "y": 105,
      "w": 74,
      "h": 60,
      "color": "#2563eb",
      "label": "30 kg"
    },
    {
      "id": "child2",
      "type": "block",
      "x": 515,
      "y": 95,
      "w": 84,
      "h": 70,
      "color": "#0d9488",
      "label": "40 kg"
    },
    {
      "id": "w1-vec",
      "type": "vector",
      "x1": 152,
      "y1": 185,
      "x2": 152,
      "y2": 265,
      "color": "#2563eb",
      "label": "30g (CCW)"
    },
    {
      "id": "w2-vec",
      "type": "vector",
      "x1": 557,
      "y1": 185,
      "x2": 557,
      "y2": 272,
      "color": "#0d9488",
      "label": "40g (CW)"
    },
    {
      "id": "fn-fulc",
      "type": "vector",
      "x1": 380,
      "y1": 165,
      "x2": 380,
      "y2": 65,
      "color": "#16a34a",
      "label": "F_N = 70g (τ = 0)"
    },
    {
      "id": "arm1",
      "type": "line",
      "x1": 152,
      "y1": 150,
      "x2": 380,
      "y2": 150,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-r1",
      "type": "label",
      "x": 230,
      "y": 140,
      "text": "r₁ = 2.0 m",
      "color": "#7c3aed"
    },
    {
      "id": "arm2",
      "type": "line",
      "x1": 380,
      "y1": 150,
      "x2": 557,
      "y2": 150,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "lbl-r2",
      "type": "label",
      "x": 425,
      "y": 140,
      "text": "r₂ = 1.5 m",
      "color": "#dc2626"
    },
    {
      "id": "eq-note55",
      "type": "label",
      "x": 165,
      "y": 310,
      "text": "τ_CCW = (30g)(2.0) = 60g  =  (40g)(1.5) = τ_CW",
      "color": "#16a34a"
    }
  ]
}
```

---

## 5.6 Newton's Second Law for Rotation

$$\alpha = \frac{\sum \tau}{I}$$

* For a **massive pulley** (with rotational inertia $I$), the string tensions on the two sides are **NOT equal** ($T_2 \neq T_1$) — their difference supplies the net torque $(T_2 - T_1)R = I\alpha$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "ceil-56",
      "type": "line",
      "x1": 115,
      "y1": 30,
      "x2": 315,
      "y2": 30,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "axle-mount",
      "type": "line",
      "x1": 215,
      "y1": 30,
      "x2": 215,
      "y2": 115,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "pulley-56",
      "type": "circle",
      "cx": 215,
      "cy": 115,
      "r": 58,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-pul",
      "type": "label",
      "x": 45,
      "y": 100,
      "text": "Solid Disk",
      "color": "#7c3aed"
    },
    {
      "id": "lbl-i",
      "type": "label",
      "x": 45,
      "y": 122,
      "text": "I = ½ MR²",
      "color": "#7c3aed"
    },
    {
      "id": "r-56",
      "type": "line",
      "x1": 215,
      "y1": 115,
      "x2": 273,
      "y2": 115,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-r56",
      "type": "label",
      "x": 235,
      "y": 108,
      "text": "R",
      "color": "#64748b"
    },
    {
      "id": "string-56",
      "type": "line",
      "x1": 273,
      "y1": 115,
      "x2": 273,
      "y2": 230,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "t-pulley",
      "type": "vector",
      "x1": 273,
      "y1": 115,
      "x2": 273,
      "y2": 172,
      "color": "#d97706",
      "label": "T (τ = TR)"
    },
    {
      "id": "t-block",
      "type": "vector",
      "x1": 273,
      "y1": 230,
      "x2": 273,
      "y2": 182,
      "color": "#16a34a"
    },
    {
      "id": "lbl-tblock",
      "type": "label",
      "x": 168,
      "y": 212,
      "text": "T (on block)",
      "color": "#16a34a"
    },
    {
      "id": "blk-56",
      "type": "block",
      "x": 238,
      "y": 230,
      "w": 70,
      "h": 52,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "mg-56",
      "type": "vector",
      "x1": 273,
      "y1": 282,
      "x2": 273,
      "y2": 334,
      "color": "#dc2626",
      "label": "mg > T"
    },
    {
      "id": "eq-box56",
      "type": "block",
      "x": 455,
      "y": 60,
      "w": 240,
      "h": 210,
      "color": "#2563eb"
    },
    {
      "id": "e56-1",
      "type": "label",
      "x": 472,
      "y": 98,
      "text": "1. Block: mg - T = ma",
      "color": "#2563eb"
    },
    {
      "id": "e56-2",
      "type": "label",
      "x": 472,
      "y": 140,
      "text": "2. Pulley: TR = Iα",
      "color": "#7c3aed"
    },
    {
      "id": "e56-3",
      "type": "label",
      "x": 472,
      "y": 182,
      "text": "3. No-Slip Link: a = Rα",
      "color": "#d97706"
    },
    {
      "id": "e56-4",
      "type": "label",
      "x": 472,
      "y": 226,
      "text": "⇒ a = mg / (m + ½M)",
      "color": "#16a34a"
    }
  ]
}
```

---

## Worked Example: Massive Pulley & Hanging Mass

> A hanging $2.0\text{ kg}$ mass unwinds a cord wrapped around a solid disk pulley ($M = 4.0\text{ kg}$, $R = 0.20\text{ m}$, $I = \frac{1}{2}MR^2$, $g = 10\text{ m/s}^2$). Find linear acceleration $a$.

1. **Hanging mass (linear 2nd law):** $mg - T = ma$
2. **Pulley (rotational 2nd law with $\alpha = a/R$):**
   $$T R = I \alpha = \left(\frac{1}{2} M R^2\right)\left(\frac{a}{R}\right) \implies T = \frac{1}{2} M a$$
3. **Substitute $T$ and solve:**
   $$mg = \left(m + \frac{1}{2}M\right) a \implies a = \frac{(2)(10)}{2 + 2} = 5.0\text{ m/s}^2$$

---

## Unit 5 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Assuming tensions on both sides of a **massive** pulley are equal (only true for massless pulleys!).
* Using degrees instead of **radians** in $v = r\omega$ or $\Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2$.
* Forgetting to include the **weight of a uniform beam** acting at its center of mass ($L/2$) in static equilibrium!

### Quick Check
1. Two disks have identical mass and radius, but Disk B has all its mass concentrated at the outer rim. Which accelerates faster under the same torque?  
   *(Answer: **Disk A** (solid), because it has smaller rotational inertia $I = \frac{1}{2}MR^2 < MR^2$!)*
2. What is the torque produced by a $50\text{ N}$ force pushed directly toward the hinge of a door?  
   *(Answer: **Zero**, since $\sin(180^\circ) = 0$ and lever arm $r_\perp = 0$.)*

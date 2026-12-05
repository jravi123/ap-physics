# Unit 8: Fluids
## AP Physics 1 — Density, Hydrostatic Pressure, Buoyancy & Bernoulli's Equation

* **8.1** Density ($\rho = m/V$) & Specific Gravity
* **8.2** Hydrostatic Pressure ($P = P_0 + \rho g h$) & Pascal's Principle
* **8.3** Buoyant Force & Archimedes' Principle ($F_B = \rho_f V_{\text{sub}} g$)
* **8.4** Continuity ($A_1 v_1 = A_2 v_2$), Bernoulli's Equation & Torricelli's Law

> **Big Idea:** Static fluids obey Newton's Laws via pressure depth gradients and buoyancy, while ideal moving fluids obey **mass conservation** (Continuity) and **energy conservation** (Bernoulli).

---

## 8.1 Internal Structure & Density

$$\rho = \frac{m}{V} \quad (\rho_{\text{water}} = 1000\text{ kg/m}^3 = 1.0\text{ g/cm}^3)$$

* Density is an **intensive property** (cutting a gold bar in half does not change $\rho$).
* For a floating object, the fraction submerged equals the density ratio: $\frac{V_{\text{sub}}}{V_{\text{obj}}} = \frac{\rho_{\text{obj}}}{\rho_{\text{fluid}}}$.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 310,
  "showGrid": true,
  "elements": [
    {
      "id": "t-81",
      "type": "label",
      "x": 110,
      "y": 38,
      "text": "Same Volume (V = 1.0 m³), Different Mass ⇒ Different Density ρ = m/V",
      "color": "#64748b"
    },
    {
      "id": "cube-wood",
      "type": "block",
      "x": 50,
      "y": 75,
      "w": 168,
      "h": 115,
      "color": "#d97706",
      "label": "Oak Wood: 600 kg"
    },
    {
      "id": "lbl-wood",
      "type": "label",
      "x": 62,
      "y": 218,
      "text": "ρ = 600 kg/m³",
      "color": "#d97706"
    },
    {
      "id": "lbl-wood2",
      "type": "label",
      "x": 62,
      "y": 244,
      "text": "(< water → floats)",
      "color": "#16a34a"
    },
    {
      "id": "cube-water",
      "type": "block",
      "x": 285,
      "y": 75,
      "w": 150,
      "h": 115,
      "color": "#2563eb",
      "label": "Water: 1000 kg"
    },
    {
      "id": "lbl-water",
      "type": "label",
      "x": 282,
      "y": 218,
      "text": "ρ = 1000 kg/m³",
      "color": "#2563eb"
    },
    {
      "id": "lbl-water2",
      "type": "label",
      "x": 282,
      "y": 244,
      "text": "(reference fluid)",
      "color": "#64748b"
    },
    {
      "id": "cube-iron",
      "type": "block",
      "x": 505,
      "y": 75,
      "w": 150,
      "h": 115,
      "color": "#7c3aed",
      "label": "Iron: 7800 kg"
    },
    {
      "id": "lbl-iron",
      "type": "label",
      "x": 502,
      "y": 218,
      "text": "ρ = 7800 kg/m³",
      "color": "#7c3aed"
    },
    {
      "id": "lbl-iron2",
      "type": "label",
      "x": 502,
      "y": 244,
      "text": "(> water → sinks)",
      "color": "#dc2626"
    },
    {
      "id": "foot-81",
      "type": "label",
      "x": 110,
      "y": 290,
      "text": "Ideal Fluid: Incompressible (const ρ) & Zero Viscosity",
      "color": "#0d9488"
    }
  ]
}
```

---

## 8.2 Hydrostatic Pressure & Pascal's Principle

$$P = \frac{F_\perp}{A}, \qquad P = P_0 + \rho g h, \qquad \frac{F_1}{A_1} = \frac{F_2}{A_2}$$

* Hydrostatic pressure depends **only on vertical depth $h$** and fluid density $\rho$ — completely independent of container shape or total fluid volume!
* **Graph Insight:** Slope of absolute $P$ vs. depth $h$ equals $\rho g$; y-intercept equals atmospheric pressure $P_0$.

![Hydrostatic absolute and gauge pressure versus depth graph](../images/unit8_pressure_depth_graph.png)

---

## 8.3 Buoyancy & Archimedes' Principle

$$F_B = \rho_{\text{fluid}} V_{\text{sub}} g = m_{\text{displaced fluid}} g$$

* Buoyancy arises because fluid pressure is **higher on the bottom** of a submerged object than on its top!
* **Floating ($\rho_{\text{obj} < \rho_f$):** $F_B = mg$ (equilibrium). **Sinking ($\rho_{\text{obj} > \rho_f$):** $F_B < mg$, and apparent weight $= mg - F_B$.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "div-83",
      "type": "line",
      "x1": 340,
      "y1": 20,
      "x2": 340,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-pres83",
      "type": "label",
      "x": 30,
      "y": 36,
      "text": "Why Buoyancy Exists (P_bot > P_top)",
      "color": "#2563eb"
    },
    {
      "id": "water-box",
      "type": "block",
      "x": 45,
      "y": 65,
      "w": 265,
      "h": 240,
      "color": "#0d9488"
    },
    {
      "id": "sub-blk",
      "type": "block",
      "x": 125,
      "y": 135,
      "w": 105,
      "h": 85,
      "color": "#7c3aed",
      "label": "Submerged"
    },
    {
      "id": "p-top",
      "type": "vector",
      "x1": 177,
      "y1": 85,
      "x2": 177,
      "y2": 132,
      "color": "#d97706",
      "label": "F_top (small)"
    },
    {
      "id": "p-bot",
      "type": "vector",
      "x1": 177,
      "y1": 298,
      "x2": 177,
      "y2": 223,
      "color": "#16a34a",
      "label": "F_bot (LARGE!)"
    },
    {
      "id": "t-fbd83",
      "type": "label",
      "x": 380,
      "y": 36,
      "text": "Floating vs. Sinking FBDs",
      "color": "#16a34a"
    },
    {
      "id": "float-blk",
      "type": "block",
      "x": 390,
      "y": 140,
      "w": 90,
      "h": 58,
      "color": "#d97706",
      "label": "Floats"
    },
    {
      "id": "fb-fl",
      "type": "vector",
      "x1": 435,
      "y1": 140,
      "x2": 435,
      "y2": 62,
      "color": "#16a34a",
      "label": "F_b = mg"
    },
    {
      "id": "mg-fl",
      "type": "vector",
      "x1": 435,
      "y1": 198,
      "x2": 435,
      "y2": 276,
      "color": "#2563eb",
      "label": "mg"
    },
    {
      "id": "sink-blk",
      "type": "block",
      "x": 565,
      "y": 165,
      "w": 90,
      "h": 58,
      "color": "#7c3aed",
      "label": "Sinks"
    },
    {
      "id": "tank-bot",
      "type": "line",
      "x1": 545,
      "y1": 223,
      "x2": 675,
      "y2": 223,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fb-sk",
      "type": "vector",
      "x1": 595,
      "y1": 165,
      "x2": 595,
      "y2": 100,
      "color": "#16a34a"
    },
    {
      "id": "fn-sk",
      "type": "vector",
      "x1": 625,
      "y1": 165,
      "x2": 625,
      "y2": 115,
      "color": "#d97706",
      "label": "F_N"
    },
    {
      "id": "lbl-fbsk",
      "type": "label",
      "x": 565,
      "y": 88,
      "text": "F_b",
      "color": "#16a34a"
    },
    {
      "id": "mg-sk",
      "type": "vector",
      "x1": 610,
      "y1": 223,
      "x2": 610,
      "y2": 310,
      "color": "#2563eb"
    },
    {
      "id": "lbl-mgsk",
      "type": "label",
      "x": 495,
      "y": 328,
      "text": "mg = F_b + F_N",
      "color": "#2563eb"
    }
  ]
}
```

---

## 8.4 Fluid Dynamics: Continuity & Bernoulli's Equation

$$A_1 v_1 = A_2 v_2 \quad (\text{Continuity — Mass Conservation})$$

$$P_1 + \frac{1}{2}\rho v_1^2 + \rho g y_1 = P_2 + \frac{1}{2}\rho v_2^2 + \rho g y_2 \quad (\text{Bernoulli — Energy/Volume})$$

* **Narrower pipe $\implies$ Faster fluid $\implies$ LOWER internal pressure!** (Venturi effect & airplane lift!)

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 360,
  "showGrid": true,
  "elements": [
    {
      "id": "t-vent",
      "type": "label",
      "x": 35,
      "y": 30,
      "text": "Venturi Pipe: A₁v₁ = A₂v₂  &  Faster Flow ⇒ Lower Pressure",
      "color": "#2563eb"
    },
    {
      "id": "pipe-top",
      "type": "pen",
      "points": [[60, 50], [250, 50], [320, 74], [480, 74], [550, 50], [660, 50]],
      "color": "#64748b",
      "strokeWidth": 3
    },
    {
      "id": "pipe-bot",
      "type": "pen",
      "points": [[60, 146], [250, 146], [320, 122], [480, 122], [550, 146], [660, 146]],
      "color": "#64748b",
      "strokeWidth": 3
    },
    {
      "id": "v1-pipe",
      "type": "vector",
      "x1": 100,
      "y1": 98,
      "x2": 180,
      "y2": 98,
      "color": "#2563eb",
      "label": "v₁ (slow)"
    },
    {
      "id": "lbl-p1",
      "type": "label",
      "x": 95,
      "y": 135,
      "text": "Wide A₁, High P₁",
      "color": "#16a34a"
    },
    {
      "id": "v2-pipe",
      "type": "vector",
      "x1": 330,
      "y1": 98,
      "x2": 470,
      "y2": 98,
      "color": "#dc2626",
      "label": "v₂ (FAST!)"
    },
    {
      "id": "lbl-p2",
      "type": "label",
      "x": 325,
      "y": 162,
      "text": "Narrow A₂, Low P₂",
      "color": "#dc2626"
    },
    {
      "id": "sep-84",
      "type": "line",
      "x1": 30,
      "y1": 180,
      "x2": 690,
      "y2": 180,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-torr",
      "type": "label",
      "x": 35,
      "y": 206,
      "text": "Torricelli's Theorem: Open Tank Exit Speed v = √(2g Δy)",
      "color": "#0d9488"
    },
    {
      "id": "tank-84",
      "type": "block",
      "x": 90,
      "y": 225,
      "w": 190,
      "h": 115,
      "color": "#0d9488",
      "label": "Open Tank (P₀)"
    },
    {
      "id": "dy-84",
      "type": "vector",
      "x1": 65,
      "y1": 225,
      "x2": 65,
      "y2": 305,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-dy84",
      "type": "label",
      "x": 22,
      "y": 270,
      "text": "Δy",
      "color": "#7c3aed"
    },
    {
      "id": "v-exit84",
      "type": "vector",
      "x1": 280,
      "y1": 305,
      "x2": 395,
      "y2": 305,
      "color": "#d97706",
      "label": "v = √(2g Δy)"
    },
    {
      "id": "jet-84",
      "type": "pen",
      "points": [[280, 305], [370, 310], [450, 326], [520, 350]],
      "color": "#2563eb",
      "strokeWidth": 3
    },
    {
      "id": "note-84",
      "type": "label",
      "x": 455,
      "y": 275,
      "text": "P₁ = P₂ = P_atm, v_top ≈ 0",
      "color": "#64748b"
    }
  ]
}
```

---

## Torricelli's Law & AP Linearization

$$v_{\text{exit}} = \sqrt{2 g h} \quad \Longleftrightarrow \quad v^2 = (2g) h$$

* Fluid draining from a small hole depth $h$ below an open tank surface exits with the exact same speed as a ball dropped from height $h$!
* Plotting $v^2$ vs. $h$ linearizes the data with slope $= 2g$.

![Torricelli efflux speed curve and v squared versus depth linearization](../images/unit8_torricelli_linearization.png)

---

## Worked Example: Floating Iceberg & Submerged Block

> **Part A:** Ice has density $917\text{ kg/m}^3$ floating in seawater ($1025\text{ kg/m}^3$). What percent of the iceberg lies underwater?
> $$\frac{V_{\text{sub}}}{V_{\text{ice}}} = \frac{\rho_{\text{ice}}}{\rho_{\text{sea}}} = \frac{917}{1025} \approx 89.5\%$$

> **Part B:** Water flows at $v_1 = 2.0\text{ m/s}$ through a horizontal pipe of radius $r_1 = 4\text{ cm}$ into a constriction of radius $r_2 = 2\text{ cm}$. Find $v_2$.
> $$A_1 v_1 = A_2 v_2 \implies \pi(4)^2(2.0) = \pi(2)^2 v_2 \implies v_2 = 4(2.0) = 8.0\text{ m/s}$$
> *(Halving pipe radius cuts area by $1/4$, quadrupling speed and dropping internal pressure!)*

---

## Unit 8 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Using **object density $\rho_{\text{obj}}$** instead of **fluid density $\rho_{\text{fluid}}$** inside $F_B = \rho_f V_{\text{sub}} g$!
* Thinking buoyancy grows deeper underwater for an incompressible sunk block (NO — $V_{\text{sub}}$ and $\Delta P = \rho g \Delta h$ are constant at all depths!).
* Thinking faster water in a constricted pipe creates **higher** pressure (NO — Bernoulli proves faster speed = **lower** static pressure!).

### Quick Check
1. Two identical-volume blocks (iron and aluminum) are held completely submerged underwater. Which feels the greater buoyant force?  
   *(Answer: **Identical buoyant force** — $F_B = \rho_{\text{water}} V g$ depends only on displaced volume!)*
2. In a hydraulic lift with $A_2 = 10 A_1$, force is multiplied by $10\times$. What happens to the distance the output piston moves?  
   *(Answer: Reduced to **$1/10$** by conservation of energy, $F_1 d_1 = F_2 d_2$!)*

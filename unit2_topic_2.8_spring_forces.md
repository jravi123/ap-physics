# Unit 2.8: Spring Forces

<a id="2.8.A.1"></a>
## Hooke's Law

An ideal spring has negligible mass and exerts a **restoring force** proportional to its displacement $\Delta \vec{x}$ from its relaxed (equilibrium) length:

$$\vec{F}_s = -k \Delta \vec{x}$$

where $k$ is the **spring constant** (in $\text{N/m}$), which measures the stiffness of the spring. The negative sign means the spring force **always points back toward equilibrium**.

>[!CALLOUT] Common Graph Check
> If you plot $|F_s|$ versus stretch $|\Delta x|$, the graph is a straight line through the origin whose **slope equals the spring constant $k$**.

**Worked Example: Determining Spring Constant**
A $0.50\text{ kg}$ block hangs at rest from a vertical spring, stretching it by $\Delta x = 0.10\text{ m}$.
At equilibrium, $k \Delta x = mg$:

$$k = \frac{mg}{\Delta x} = \frac{(0.50)(9.8)}{0.10} = 49\text{ N/m}$$

## Interactive Diagram: Vertical Spring at Equilibrium

Compare the relaxed spring (left) with the stretched spring supporting the $0.50\text{ kg}$ block at equilibrium (right), where upward restoring force $F_s = k\Delta x$ balances $mg$:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "ceil-28",
      "type": "line",
      "x1": 90,
      "y1": 40,
      "x2": 620,
      "y2": 40,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "sp-relaxed",
      "type": "spring",
      "x1": 210,
      "y1": 40,
      "x2": 210,
      "y2": 150,
      "coils": 7,
      "color": "#64748b"
    },
    {
      "id": "lbl-rel",
      "type": "label",
      "x": 35,
      "y": 135,
      "text": "Relaxed (Δx = 0)",
      "color": "#64748b"
    },
    {
      "id": "ref-line",
      "type": "line",
      "x1": 180,
      "y1": 150,
      "x2": 580,
      "y2": 150,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "sp-stretched",
      "type": "spring",
      "x1": 450,
      "y1": 40,
      "x2": 450,
      "y2": 210,
      "coils": 7,
      "color": "#0d9488"
    },
    {
      "id": "dx-vec",
      "type": "vector",
      "x1": 360,
      "y1": 150,
      "x2": 360,
      "y2": 210,
      "color": "#d97706"
    },
    {
      "id": "dx-lbl",
      "type": "label",
      "x": 238,
      "y": 190,
      "text": "Δx = 0.10 m",
      "color": "#d97706"
    },
    {
      "id": "blk-28",
      "type": "block",
      "x": 405,
      "y": 210,
      "w": 90,
      "h": 54,
      "color": "#2563eb",
      "label": "0.50 kg"
    },
    {
      "id": "fs-up",
      "type": "vector",
      "x1": 450,
      "y1": 210,
      "x2": 450,
      "y2": 115,
      "color": "#16a34a"
    },
    {
      "id": "fs-up-lbl",
      "type": "label",
      "x": 490,
      "y": 126,
      "text": "F_s = kΔx = 4.9 N",
      "color": "#16a34a"
    },
    {
      "id": "mg-down",
      "type": "vector",
      "x1": 450,
      "y1": 264,
      "x2": 450,
      "y2": 322,
      "color": "#dc2626",
      "label": "mg = 4.9 N"
    }
  ]
}
```

![Hooke's Law Graph: Slope Equals Spring Constant k and Area Equals Elastic PE](images/unit2_hookes_law_graph.png)

## Interactive Lab: Pull & Release Hooke's Law Spring

Drag the mass left or right from $x = 0$ and adjust the spring stiffness $k$ to observe how $\vec{F}_s = -k\Delta\vec{x}$ always points back toward equilibrium:

```physics-sim
{
  "scenario": "spring",
  "title": "Unit 2.8 Lab: Hooke's Law Restoring Force",
  "allowScenarioSwitch": false,
  "mass1": 2,
  "springK": 30,
  "damping": 0.04,
  "showVectors": true
}
```

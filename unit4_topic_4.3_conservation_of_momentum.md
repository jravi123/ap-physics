# Unit 4.3: Conservation of Linear Momentum

<a id="4.3.A.1"></a>
## Center-of-Mass Velocity and Conservation

For a system of objects, total momentum is $\vec{p}_{\text{tot}} = \sum \vec{p}_i = \sum m_i \vec{v}_i$, and the center-of-mass velocity is:

$$\vec{v}_{\text{cm}} = \frac{\sum \vec{p}_i}{\sum m_i} = \frac{\sum m_i \vec{v}_i}{\sum m_i}$$

If the **net external force** on a selected system is **zero**, then:
1.  Total linear momentum $\vec{p}_{\text{tot}}$ is **constant** ($\sum \vec{p}_i = \sum \vec{p}_f$).
2.  The center-of-mass velocity $\vec{v}_{\text{cm}}$ remains **constant**, even while internal objects collide or push apart!

>[!CALLOUT] Boundary Statement
> AP Physics 1 covers quantitative 1D conservation of momentum and semiquantitative 2D momentum analysis (no simultaneous 2D equation solving required on the exam).

## Interactive Diagram: Constant Center-of-Mass Velocity ($v_{\text{cm}}$)

When $\vec{F}_{\text{net,ext}} = 0$, internal interactions can change individual velocities dramatically, yet the system's center-of-mass velocity $\vec{v}_{\text{cm}}$ stays strictly unchanged:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 300,
  "showGrid": true,
  "elements": [
    {
      "id": "lbl-bef",
      "type": "label",
      "x": 35,
      "y": 38,
      "text": "BEFORE Interaction (Isolated System, F_ext = 0)",
      "color": "#2563eb"
    },
    {
      "id": "b-m1",
      "type": "circle",
      "cx": 120,
      "cy": 95,
      "r": 22,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "b-v1",
      "type": "vector",
      "x1": 142,
      "y1": 95,
      "x2": 260,
      "y2": 95,
      "color": "#2563eb",
      "label": "v₁ = 6 m/s"
    },
    {
      "id": "b-m2",
      "type": "circle",
      "cx": 420,
      "cy": 95,
      "r": 22,
      "color": "#0d9488",
      "label": "m (rest)"
    },
    {
      "id": "b-cm",
      "type": "circle",
      "cx": 270,
      "cy": 95,
      "r": 8,
      "color": "#d97706"
    },
    {
      "id": "b-vcm",
      "type": "vector",
      "x1": 270,
      "y1": 135,
      "x2": 345,
      "y2": 135,
      "color": "#d97706"
    },
    {
      "id": "b-vcm-lbl",
      "type": "label",
      "x": 356,
      "y": 141,
      "text": "v_cm = 3 m/s",
      "color": "#d97706"
    },
    {
      "id": "sep-43",
      "type": "line",
      "x1": 30,
      "y1": 162,
      "x2": 690,
      "y2": 162,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-aft",
      "type": "label",
      "x": 35,
      "y": 195,
      "text": "AFTER Elastic Collision (Total p and v_cm UNCHANGED)",
      "color": "#16a34a"
    },
    {
      "id": "a-m1",
      "type": "circle",
      "cx": 380,
      "cy": 245,
      "r": 22,
      "color": "#2563eb",
      "label": "m (v₁'=0)"
    },
    {
      "id": "a-m2",
      "type": "circle",
      "cx": 520,
      "cy": 245,
      "r": 22,
      "color": "#0d9488",
      "label": "m"
    },
    {
      "id": "a-v2",
      "type": "vector",
      "x1": 542,
      "y1": 245,
      "x2": 660,
      "y2": 245,
      "color": "#0d9488",
      "label": "v₂' = 6 m/s"
    },
    {
      "id": "a-cm",
      "type": "circle",
      "cx": 450,
      "cy": 245,
      "r": 8,
      "color": "#d97706"
    },
    {
      "id": "a-vcm",
      "type": "vector",
      "x1": 450,
      "y1": 284,
      "x2": 525,
      "y2": 284,
      "color": "#d97706"
    },
    {
      "id": "a-vcm-lbl",
      "type": "label",
      "x": 536,
      "y": 290,
      "text": "v_cm = 3 m/s (same!)",
      "color": "#d97706"
    }
  ]
}
```

## Interactive Lab: Zero Net External Force (Action-Reaction)

In an isolated two-cart system on a frictionless track, internal spring forces produce equal and opposite impulses ($\vec{J}_1 = -\vec{J}_2$), so $p_1 + p_2 = 0$ after release:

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

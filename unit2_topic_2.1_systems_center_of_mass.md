# Unit 2.1: Systems and Center of Mass

<a id="2.1.A.1"></a>
## Systems vs. Objects

A **system** is any collection of objects you choose to analyze together. Everything outside the chosen boundary is the **environment**.

*   If internal interactions between parts of a system do not affect the macroscopic motion you care about, the system can be modeled as a single **object** located at its center of mass.
*   Choosing a smart system boundary can make an external force become an internal force (which cancels out in pairs!).

<a id="2.1.B.1"></a>
## Center of Mass

For symmetrical mass distributions, the center of mass lies on lines of symmetry. Along any coordinate axis, the center of mass of discrete particles is:

$$\vec{x}_{\text{cm}} = \frac{\sum m_i \vec{x}_i}{\sum m_i}$$

>[!CALLOUT] Boundary Statement
> On the AP Physics 1 Exam, center-of-mass calculations are limited to systems of five or fewer particles in 2D or highly symmetrical shapes.

**Worked Example: Two-Mass Center of Mass**
A $2.0\text{ kg}$ mass sits at $x = 0\text{ m}$ and a $6.0\text{ kg}$ mass sits at $x = 4.0\text{ m}$.

$$x_{\text{cm}} = \frac{(2.0)(0) + (6.0)(4.0)}{2.0 + 6.0} = \frac{24.0}{8.0} = 3.0\text{ m}$$

Notice that the center of mass always sits closer to the heavier object!

## Interactive Diagram: System Boundary & Center of Mass

The dashed boundary below defines the two-mass **system** ($m_1 = 2.0\text{ kg}$ at $x = 0\text{ m}$ and $m_2 = 6.0\text{ kg}$ at $x = 4.0\text{ m}$). Notice how the amber center-of-mass marker sits at $x_{\text{cm}} = 3.0\text{ m}$, much closer to the heavier mass. Try dragging either mass or adding a third mass!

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

# Unit 3.3: Potential Energy

<a id="3.3.A.1"></a>
## Potential Energy Belongs to a System

A **single object alone cannot have potential energy**. Potential energy ($U$) is a scalar property stored in the relative positions of **two or more objects** interacting via conservative forces (such as a block-Earth system or a block-spring system).

<a id="3.3.A.4"></a>
## Elastic and Gravitational Potential Energy

1.  **Elastic Potential Energy** of a spring stretched or compressed by $\Delta x$:
    $$U_s = \frac{1}{2} k (\Delta x)^2$$
2.  **Gravitational Potential Energy (near Earth's surface):**
    $$\Delta U_g = mg\Delta y$$
3.  **Universal Gravitational Potential Energy** (two spherical masses $m_1, m_2$ separated by $r$, with $U_g = 0$ at $r \to \infty$):
    $$U_g = -G\frac{m_1 m_2}{r}$$

>[!CALLOUT] Choosing Zero Potential Energy
> You are free to define $y = 0$ wherever it simplifies your problem, because only **changes** in potential energy ($\Delta U_g$) affect physical motion near Earth's surface.

## Interactive Diagram: Gravitational & Elastic Potential Energy Systems

Potential energy is always stored in the **relative configuration of a system** (Block + Earth on the left; Block + Spring on the right). Try moving the dashed $y = 0$ reference line or stretching the spring block!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-33",
      "type": "line",
      "x1": 355,
      "y1": 20,
      "x2": 355,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-ug",
      "type": "label",
      "x": 40,
      "y": 38,
      "text": "Block–Earth System: ΔU_g = mgΔy",
      "color": "#2563eb"
    },
    {
      "id": "y0-line",
      "type": "line",
      "x1": 40,
      "y1": 255,
      "x2": 325,
      "y2": 255,
      "dashed": true,
      "color": "#16a34a"
    },
    {
      "id": "y0-lbl",
      "type": "label",
      "x": 50,
      "y": 280,
      "text": "Chosen Reference Datum: y = 0",
      "color": "#16a34a"
    },
    {
      "id": "blk-high",
      "type": "block",
      "x": 140,
      "y": 95,
      "w": 84,
      "h": 54,
      "color": "#2563eb",
      "label": "Mass m"
    },
    {
      "id": "dy-vec",
      "type": "vector",
      "x1": 250,
      "y1": 255,
      "x2": 250,
      "y2": 122,
      "color": "#d97706",
      "label": "Δy = h"
    },
    {
      "id": "t-us",
      "type": "label",
      "x": 385,
      "y": 38,
      "text": "Block–Spring System: U_s = ½k(Δx)²",
      "color": "#0d9488"
    },
    {
      "id": "wall-33",
      "type": "line",
      "x1": 400,
      "y1": 100,
      "x2": 400,
      "y2": 250,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "floor-33",
      "type": "line",
      "x1": 400,
      "y1": 250,
      "x2": 690,
      "y2": 250,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "eq-33",
      "type": "line",
      "x1": 510,
      "y1": 120,
      "x2": 510,
      "y2": 280,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "eq-lbl-33",
      "type": "label",
      "x": 488,
      "y": 298,
      "text": "x = 0",
      "color": "#64748b"
    },
    {
      "id": "sp-33",
      "type": "spring",
      "x1": 400,
      "y1": 215,
      "x2": 585,
      "y2": 215,
      "coils": 8,
      "color": "#0d9488",
      "label": "Spring k"
    },
    {
      "id": "blk-sp33",
      "type": "block",
      "x": 585,
      "y": 182,
      "w": 72,
      "h": 68,
      "color": "#7c3aed",
      "label": "m"
    },
    {
      "id": "dx-vec-33",
      "type": "vector",
      "x1": 510,
      "y1": 150,
      "x2": 620,
      "y2": 150,
      "color": "#dc2626",
      "label": "Δx"
    }
  ]
}
```

![Universal Gravitational Potential Energy Well vs. Elastic Potential Energy Parabola](images/unit3_universal_potential_energy.png)

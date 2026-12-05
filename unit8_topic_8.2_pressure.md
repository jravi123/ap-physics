# Unit 8.2: Pressure

<a id="8.2.A.1"></a>
## Surface Pressure and Hydrostatic Fluid Pressure

**Pressure** ($P$) is a **scalar** quantity equal to the magnitude of perpendicular force per unit area (units: Pascals, $1\text{ Pa} = 1\text{ N/m}^2$):

$$P = \frac{F_{\perp}}{A}$$

At depth $h$ below the top surface of an incompressible fluid of density $\rho$ exposed to a reference pressure $P_0$ (such as $P_{\text{atm}} \approx 1.0 \times 10^5\text{ Pa}$):

$$P_{\text{gauge}} = \rho g h, \qquad P = P_0 + \rho g h$$

>[!CALLOUT] Depth Only, Not Container Shape!
> Hydrostatic pressure $P = P_0 + \rho g h$ depends only on vertical depth $h$, fluid density $\rho$, and $g$. It does **not** depend on the width or shape of the container!

## Interactive Diagram: Hydrostatic Pressure Depends Only on Depth $h$

Both containers hold the same fluid open to atmospheric pressure $P_0$. At identical vertical depth $h$, the pressure $P_A = P_B = P_0 + \rho g h$ is **identical** despite the wide tank holding far more total liquid than the narrow column:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "tank-wide",
      "type": "block",
      "x": 65,
      "y": 95,
      "w": 240,
      "h": 180,
      "color": "#2563eb"
    },
    {
      "id": "tank-narrow",
      "type": "block",
      "x": 465,
      "y": 95,
      "w": 75,
      "h": 180,
      "color": "#2563eb"
    },
    {
      "id": "surf-line",
      "type": "line",
      "x1": 45,
      "y1": 95,
      "x2": 600,
      "y2": 95,
      "dashed": true,
      "color": "#0d9488"
    },
    {
      "id": "p0-1",
      "type": "vector",
      "x1": 185,
      "y1": 35,
      "x2": 185,
      "y2": 90,
      "color": "#d97706",
      "label": "P₀ (atm)"
    },
    {
      "id": "p0-2",
      "type": "vector",
      "x1": 502,
      "y1": 35,
      "x2": 502,
      "y2": 90,
      "color": "#d97706",
      "label": "P₀ (atm)"
    },
    {
      "id": "depth-line",
      "type": "line",
      "x1": 45,
      "y1": 235,
      "x2": 600,
      "y2": 235,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "h-vec",
      "type": "vector",
      "x1": 370,
      "y1": 95,
      "x2": 370,
      "y2": 235,
      "color": "#7c3aed",
      "label": "Same depth h"
    },
    {
      "id": "pt-a",
      "type": "circle",
      "cx": 185,
      "cy": 235,
      "r": 8,
      "color": "#dc2626"
    },
    {
      "id": "lbl-pa",
      "type": "label",
      "x": 140,
      "y": 265,
      "text": "P_A = P₀ + ρgh",
      "color": "#dc2626"
    },
    {
      "id": "pt-b",
      "type": "circle",
      "cx": 502,
      "cy": 235,
      "r": 8,
      "color": "#dc2626"
    },
    {
      "id": "lbl-pb",
      "type": "label",
      "x": 452,
      "y": 265,
      "text": "P_B = P₀ + ρgh",
      "color": "#dc2626"
    },
    {
      "id": "foot-82",
      "type": "label",
      "x": 185,
      "y": 305,
      "text": "P_A = P_B (container width does NOT affect pressure!)",
      "color": "#16a34a"
    }
  ]
}
```

**Worked Example: Pressure vs. Depth Graph**
If a pressure sensor measures $P$ at various depths $h$ in an unknown liquid and you plot $P$ on the vertical axis vs. $h$ on the horizontal axis, the **slope equals $\rho g$** and the vertical intercept equals $P_0$.

![Hydrostatic Pressure vs. Depth Graph Comparing Liquids of Different Densities](images/unit8_pressure_depth_graph.png)

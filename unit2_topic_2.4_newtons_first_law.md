# Unit 2.4: Newton's First Law

<a id="2.4.A.1"></a>
## Net Force and Translational Equilibrium

The **net force** on a system is the vector sum of all external forces exerted on it. A system is in **translational equilibrium** when:

$$\sum \vec{F}_i = 0$$

<a id="2.4.A.3"></a>
## Newton's First Law (Law of Inertia)

If the net external force on a system is zero, the velocity of that system remains **constant** (either at rest or moving in a straight line at constant speed).

>[!CALLOUT] Equilibrium Per Axis
> Forces can be balanced in one dimension (for example, $\sum F_y = 0$, $N = mg$) while unbalanced in another ($\sum F_x \neq 0$). Velocity changes **only** along the axis with a nonzero net force!

**Worked Example: Constant-Velocity Pull**
A crate is pulled across a rough floor at a **constant velocity** of $2.0\text{ m/s}$ by a horizontal rope with tension $T = 45\text{ N}$. Because acceleration is zero, $\sum F_x = 0$, so kinetic friction must also have magnitude $f_k = 45\text{ N}$ opposing the motion.

## Interactive Diagram: Dynamic Equilibrium at Constant Velocity

Even though the crate is moving right at $v = 2.0\text{ m/s}$, the horizontal arrows ($T = 45\text{ N}$ and $f_k = 45\text{ N}$) and vertical arrows ($F_N$ and $mg$) are **exactly balanced** ($\sum \vec{F} = 0$, $a = 0$). Try lengthening $T$ to see what breaks equilibrium!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "floor-24",
      "type": "line",
      "x1": 60,
      "y1": 225,
      "x2": 660,
      "y2": 225,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "crate-24",
      "type": "block",
      "x": 300,
      "y": 145,
      "w": 120,
      "h": 80,
      "color": "#64748b",
      "label": "Crate (a = 0)"
    },
    {
      "id": "vel-24",
      "type": "vector",
      "x1": 460,
      "y1": 68,
      "x2": 585,
      "y2": 68,
      "color": "#7c3aed",
      "label": "v = 2.0 m/s (const)"
    },
    {
      "id": "fn-24",
      "type": "vector",
      "x1": 360,
      "y1": 145,
      "x2": 360,
      "y2": 55,
      "color": "#16a34a",
      "label": "F_N = mg"
    },
    {
      "id": "fg-24",
      "type": "vector",
      "x1": 360,
      "y1": 225,
      "x2": 360,
      "y2": 308,
      "color": "#2563eb",
      "label": "F_g = mg"
    },
    {
      "id": "t-24",
      "type": "vector",
      "x1": 420,
      "y1": 185,
      "x2": 580,
      "y2": 185,
      "color": "#d97706",
      "label": "T = 45 N"
    },
    {
      "id": "fk-24",
      "type": "vector",
      "x1": 300,
      "y1": 185,
      "x2": 140,
      "y2": 185,
      "color": "#dc2626"
    },
    {
      "id": "fk-lbl-24",
      "type": "label",
      "x": 145,
      "y": 170,
      "text": "f_k = 45 N",
      "color": "#dc2626"
    },
    {
      "id": "eq-lbl-24",
      "type": "label",
      "x": 45,
      "y": 42,
      "text": "ΣF_x = 45 - 45 = 0  |  ΣF_y = F_N - mg = 0",
      "color": "#16a34a"
    }
  ]
}
```

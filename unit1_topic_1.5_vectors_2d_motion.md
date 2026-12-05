# Unit 1.5: Vectors and Motion in Two Dimensions

<a id="1.5.A.1"></a>
## Resolving Vectors into Perpendicular Components

Any two-dimensional vector $\vec{v}$ at an angle $\theta$ above the horizontal splits into two independent perpendicular components:

$$v_x = v \cos\theta, \qquad v_y = v \sin\theta, \qquad v = \sqrt{v_x^2 + v_y^2}, \qquad \tan\theta = \frac{v_y}{v_x}$$

## Interactive Diagram: 2D Vector Components & Projectile Apex

Inspect how a launch velocity splits into perpendicular $v_x$ and $v_y$ components (left), and notice that at the apex (right), $v_y = 0$ while $v_x$ and downward acceleration $g$ stay nonzero. Click any vector to adjust its angle or length!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-15",
      "type": "line",
      "x1": 340,
      "y1": 20,
      "x2": 340,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-left",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "2D Vector Decomposition",
      "color": "#2563eb"
    },
    {
      "id": "v-hyp",
      "type": "vector",
      "x1": 70,
      "y1": 250,
      "x2": 250,
      "y2": 110,
      "color": "#2563eb"
    },
    {
      "id": "lbl-v",
      "type": "label",
      "x": 115,
      "y": 165,
      "text": "v₀",
      "color": "#2563eb"
    },
    {
      "id": "v-x",
      "type": "vector",
      "x1": 70,
      "y1": 250,
      "x2": 250,
      "y2": 250,
      "color": "#16a34a"
    },
    {
      "id": "lbl-vx",
      "type": "label",
      "x": 105,
      "y": 278,
      "text": "v_x = v₀ cosθ",
      "color": "#16a34a"
    },
    {
      "id": "v-y",
      "type": "vector",
      "x1": 250,
      "y1": 250,
      "x2": 250,
      "y2": 110,
      "color": "#dc2626",
      "label": "v_y = v₀ sinθ"
    },
    {
      "id": "lbl-theta",
      "type": "label",
      "x": 112,
      "y": 240,
      "text": "θ",
      "color": "#d97706"
    },
    {
      "id": "t-right",
      "type": "label",
      "x": 385,
      "y": 38,
      "text": "Projectile at Apex (v_y = 0)",
      "color": "#7c3aed"
    },
    {
      "id": "ground-15",
      "type": "line",
      "x1": 370,
      "y1": 265,
      "x2": 690,
      "y2": 265,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "arc-15",
      "type": "pen",
      "points": [[390, 265], [430, 180], [480, 125], [530, 105], [580, 125], [630, 180], [670, 265]],
      "color": "#7c3aed",
      "strokeWidth": 2.5
    },
    {
      "id": "apex-ball",
      "type": "circle",
      "cx": 530,
      "cy": 105,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "apex-vx",
      "type": "vector",
      "x1": 542,
      "y1": 105,
      "x2": 640,
      "y2": 105,
      "color": "#16a34a",
      "label": "v_x (const)"
    },
    {
      "id": "apex-g",
      "type": "vector",
      "x1": 530,
      "y1": 117,
      "x2": 530,
      "y2": 195,
      "color": "#dc2626",
      "label": "a = g ↓"
    },
    {
      "id": "apex-note",
      "type": "label",
      "x": 405,
      "y": 295,
      "text": "a_x = 0, a_y = -g throughout flight",
      "color": "#64748b"
    }
  ]
}
```

<a id="1.5.B.1"></a>
## Independence of 2D Motion and Projectiles

Two-dimensional motion is analyzed by applying the 1D kinematic equations separately to $x$ and $y$ (sharing only time $t$).

**Projectile motion** is a special case of 2D motion where:
*   Horizontal acceleration is zero ($a_x = 0$), so $v_x = v_{x0}$ stays constant.
*   Vertical acceleration is constant ($a_y = -g$), so $v_y = v_{y0} - gt$ and $\Delta y = v_{y0}t - \frac{1}{2}gt^2$.

>[!CALLOUT] At the Apex of a Projectile
> At the highest point of its arc, $v_y = 0$, **not** $v = 0$ and **not** $a = 0$! Horizontal velocity $v_x$ continues unchanged and downward acceleration remains $g$.

## Interactive Experiment: Pull & Release Projectile

Pull the slingshot projectile back to aim, inspect the dashed parabolic prediction, and release to observe equal-time strobe dots and live $v_x$ and $v_y$ component arrows:

```physics-sim
{
  "scenario": "projectile",
  "title": "Unit 1.5 Lab: 2D Projectile Motion",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "showVectors": true
}
```

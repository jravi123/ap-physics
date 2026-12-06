# Unit 0: Vectors & Free-Body Diagrams

Before writing a single equation of motion, physicists draw a **Free-Body Diagram (FBD)**. An FBD isolates one object and shows every external force acting on it as an arrow whose direction shows where the force pushes or pulls, and whose length reflects its magnitude. A labelled coordinate system is a starting point to draw a FBD. The object is assumed dimensionless. A dot is placed at the center of the coordinate system to depict the object. All force arrows radiate outward from the center of the coordinate system. 

## Reading & Editing an Interactive Free-Body Diagram

Below is a block resting on a surface with three forces drawn on it:
* **Gravity ($W = mg$)** pointing straight down in blue.
* **Normal Force ($N$)** pointing straight up in green.
* **Applied Pull ($F_{\text{app}}$)** pointing to the right in red.

Try selecting any arrow to move it, or pick the **Vector** tool from the toolbar to add a **Friction ($f_k$)** vector pointing left! Hold `Shift` while dragging a vector to snap cleanly to 15 degree increments.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "floor-axis",
      "type": "line",
      "x1": 100,
      "y1": 230,
      "x2": 620,
      "y2": 230,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "mass-block",
      "type": "block",
      "x": 300,
      "y": 150,
      "w": 110,
      "h": 80,
      "color": "#334155",
      "label": "m = 5 kg"
    },
    {
      "id": "weight-vec",
      "type": "vector",
      "x1": 355,
      "y1": 190,
      "x2": 355,
      "y2": 300,
      "color": "#2563eb",
      "label": "mg = 49 N"
    },
    {
      "id": "normal-vec",
      "type": "vector",
      "x1": 355,
      "y1": 190,
      "x2": 355,
      "y2": 80,
      "color": "#16a34a",
      "label": "N = 49 N"
    },
    {
      "id": "applied-vec",
      "type": "vector",
      "x1": 410,
      "y1": 190,
      "x2": 530,
      "y2": 190,
      "color": "#dc2626",
      "label": "F_app"
    }
  ]
}
```

## Vector Components

Any force vector $\vec{F}$ at an angle $\theta$ above the horizontal splits into two perpendicular components:

$$F_x = F \cos\theta, \qquad F_y = F \sin\theta$$

When all horizontal forces balance ($\sum F_x = 0$) and all vertical forces balance ($\sum F_y = 0$), the object is in **mechanical equilibrium** and its acceleration is zero.

## Practice Canvas: Draw Your Own Inclined Ramp Setup

Use the blank canvas below to sketch a block on an inclined plane:
1. Select **Incline** and drag out a triangular ramp.
2. Place a **Mass** block near the middle of the slope.
3. Add **Vector** arrows for Gravity ($mg$ straight down), Normal Force ($N$ perpendicular to the ramp), and Friction ($f$ parallel to the ramp).

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": []
}
```

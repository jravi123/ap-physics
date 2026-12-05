# Unit 1.2: Displacement, Velocity, and Acceleration

<a id="1.2.A.1"></a>
## The Object Model and Displacement

In AP Physics 1 kinematics, we often use the **object model**: we ignore an object's size, shape, and internal structure and treat it as a single point with properties such as mass.

**Displacement** is the change in an object's position:

$$\Delta x = x - x_0$$

>[!CALLOUT] Displacement vs. Distance
> Displacement depends only on the starting position $x_0$ and final position $x$. If you walk around a circular track of circumference $400\text{ m}$ and finish where you started, your distance is $400\text{ m}$ but your displacement is $\Delta x = 0\text{ m}$.

<a id="1.2.B.1"></a>
## Average Velocity and Average Acceleration

Averages of velocity and acceleration are computed using the initial and final states over a time interval $\Delta t$:

$$\vec{v}_{\text{avg}} = \frac{\Delta \vec{x}}{\Delta t}, \qquad \vec{a}_{\text{avg}} = \frac{\Delta \vec{v}}{\Delta t}$$

As $\Delta t$ becomes very small, the average velocity or acceleration approaches the **instantaneous** velocity or instantaneous acceleration.

<a id="1.2.B.4"></a>
## When Is an Object Accelerating?

An object is accelerating whenever the **magnitude** and/or **direction** of its velocity changes:
1.  Speeding up (velocity and acceleration point in the **same** direction).
2.  Slowing down (velocity and acceleration point in **opposite** directions).
3.  Turning at constant speed (direction of velocity changes, such as circular motion).

>[!CALLOUT] Common AP Exam Misconception
> Negative acceleration does NOT always mean slowing down! If an object moves in the negative direction ($v < 0$) and has negative acceleration ($a < 0$), both point the same way, so the object is **speeding up** in the negative direction.

**Worked Example: Average Acceleration**
A cart moves at $v_0 = +6.0\text{ m/s}$ and slows uniformly to $v = +2.0\text{ m/s}$ over $\Delta t = 2.0\text{ s}$.

$$a_{\text{avg}} = \frac{2.0 - 6.0}{2.0} = -2.0\text{ m/s}^2$$

## Interactive Diagram: Distance vs. Displacement & Acceleration Cases

Explore the circular track (zero displacement after a full lap) and the three ways velocity can change. Try selecting and flipping the red acceleration arrows to compare speeding up vs. slowing down!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "divider",
      "type": "line",
      "x1": 280,
      "y1": 20,
      "x2": 280,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "track-title",
      "type": "label",
      "x": 45,
      "y": 40,
      "text": "1 Full Lap: d = 400 m",
      "color": "#2563eb"
    },
    {
      "id": "track-circle",
      "type": "circle",
      "cx": 140,
      "cy": 165,
      "r": 74,
      "color": "#2563eb"
    },
    {
      "id": "start-dot",
      "type": "circle",
      "cx": 140,
      "cy": 91,
      "r": 7,
      "color": "#16a34a"
    },
    {
      "id": "start-lbl",
      "type": "label",
      "x": 75,
      "y": 78,
      "text": "Start = Finish",
      "color": "#16a34a"
    },
    {
      "id": "disp-zero",
      "type": "label",
      "x": 65,
      "y": 275,
      "text": "Net Δx = x - x₀ = 0 m",
      "color": "#dc2626"
    },
    {
      "id": "case1-title",
      "type": "label",
      "x": 310,
      "y": 42,
      "text": "1. Speeding Up (v and a same direction)",
      "color": "#16a34a"
    },
    {
      "id": "c1-v",
      "type": "vector",
      "x1": 320,
      "y1": 80,
      "x2": 450,
      "y2": 80,
      "color": "#2563eb",
      "label": "v"
    },
    {
      "id": "c1-a",
      "type": "vector",
      "x1": 500,
      "y1": 80,
      "x2": 600,
      "y2": 80,
      "color": "#dc2626",
      "label": "a"
    },
    {
      "id": "case2-title",
      "type": "label",
      "x": 310,
      "y": 145,
      "text": "2. Slowing Down (v and a opposite)",
      "color": "#d97706"
    },
    {
      "id": "c2-v",
      "type": "vector",
      "x1": 320,
      "y1": 185,
      "x2": 450,
      "y2": 185,
      "color": "#2563eb",
      "label": "v"
    },
    {
      "id": "c2-a",
      "type": "vector",
      "x1": 600,
      "y1": 185,
      "x2": 500,
      "y2": 185,
      "color": "#dc2626",
      "label": "a"
    },
    {
      "id": "case3-title",
      "type": "label",
      "x": 310,
      "y": 245,
      "text": "3. Turning at Constant Speed (a ⊥ v)",
      "color": "#7c3aed"
    },
    {
      "id": "c3-obj",
      "type": "circle",
      "cx": 380,
      "cy": 300,
      "r": 14,
      "color": "#64748b"
    },
    {
      "id": "c3-v",
      "type": "vector",
      "x1": 394,
      "y1": 300,
      "x2": 520,
      "y2": 300,
      "color": "#2563eb",
      "label": "v (tangent)"
    },
    {
      "id": "c3-a",
      "type": "vector",
      "x1": 380,
      "y1": 286,
      "x2": 380,
      "y2": 255,
      "color": "#dc2626"
    },
    {
      "id": "c3-a-lbl",
      "type": "label",
      "x": 392,
      "y": 274,
      "text": "a_c (inward)",
      "color": "#dc2626"
    }
  ]
}
```

# Unit 3.2: Work

<a id="3.2.A.1"></a>
## Work and Energy Transfer

**Work** ($W$) is the transfer of energy into or out of a system by a force acting over a displacement:

$$W = F_{\parallel} d = Fd\cos\theta$$

where $\theta$ is the angle between the force vector $\vec{F}$ and displacement $\vec{d}$.
*   Forces **perpendicular** to displacement ($\theta = 90^\circ$, like normal force on a flat table or centripetal force in circular motion) do **zero work**.
*   **Conservative forces** (gravity, spring force) do path-independent work; **nonconservative forces** (friction, air resistance) do path-dependent work and dissipate mechanical energy ($\Delta E_{\text{mech}} = F_f d\cos\theta$).
*   On a graph of $F_{\parallel}$ vs. position $x$, **work equals the area under the curve**.

## Interactive Diagram: Force Angle & Work ($W = Fd\cos\theta$)

Only the horizontal component $F_{\parallel} = F\cos\theta$ parallel to displacement $\vec{d}$ transfers kinetic energy; perpendicular forces ($F_{\perp}$, $F_N$, $F_g$) do **zero work**. Try dragging the pull vector $\vec{F}$ steeper or flatter to see how $\theta$ controls $F_{\parallel}$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "floor-32",
      "type": "line",
      "x1": 60,
      "y1": 235,
      "x2": 660,
      "y2": 235,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "blk-32",
      "type": "block",
      "x": 150,
      "y": 155,
      "w": 100,
      "h": 80,
      "color": "#64748b",
      "label": "m"
    },
    {
      "id": "f-pull",
      "type": "vector",
      "x1": 250,
      "y1": 195,
      "x2": 430,
      "y2": 85,
      "color": "#dc2626"
    },
    {
      "id": "lbl-fpull",
      "type": "label",
      "x": 265,
      "y": 90,
      "text": "F (at angle θ)",
      "color": "#dc2626"
    },
    {
      "id": "f-par",
      "type": "vector",
      "x1": 250,
      "y1": 195,
      "x2": 430,
      "y2": 195,
      "color": "#16a34a"
    },
    {
      "id": "lbl-fpar",
      "type": "label",
      "x": 300,
      "y": 222,
      "text": "F_∥ = F cosθ (does work!)",
      "color": "#16a34a"
    },
    {
      "id": "f-perp-guide",
      "type": "line",
      "x1": 430,
      "y1": 195,
      "x2": 430,
      "y2": 85,
      "dashed": true,
      "color": "#d97706"
    },
    {
      "id": "lbl-fperp",
      "type": "label",
      "x": 446,
      "y": 146,
      "text": "F_⊥ = F sinθ (W = 0)",
      "color": "#d97706"
    },
    {
      "id": "lbl-theta32",
      "type": "label",
      "x": 292,
      "y": 186,
      "text": "θ",
      "color": "#dc2626"
    },
    {
      "id": "fn-32",
      "type": "vector",
      "x1": 200,
      "y1": 155,
      "x2": 200,
      "y2": 85,
      "color": "#0d9488"
    },
    {
      "id": "lbl-fn32",
      "type": "label",
      "x": 88,
      "y": 122,
      "text": "F_N (W = 0)",
      "color": "#0d9488"
    },
    {
      "id": "fg-32",
      "type": "vector",
      "x1": 200,
      "y1": 235,
      "x2": 200,
      "y2": 300,
      "color": "#2563eb",
      "label": "F_g (W = 0)"
    },
    {
      "id": "disp-32",
      "type": "vector",
      "x1": 260,
      "y1": 275,
      "x2": 580,
      "y2": 275,
      "color": "#7c3aed",
      "label": "Displacement d"
    }
  ]
}
```

<a id="3.2.A.4"></a>
## The Work-Energy Theorem

The net work done by all forces acting on an object equals the change in its kinetic energy:

$$\Delta K = \sum W_i = \sum F_{\parallel, i} d$$

**Worked Example: Constant Force over Equal Distances**
A constant horizontal force $F_0$ pushes a block from rest from $x=0$ to $x=0.5\text{ m}$ ($\Delta K_1$) and from $x=0.5\text{ m}$ to $x=1.0\text{ m}$ ($\Delta K_2$). Because $F_0$ and $\Delta x = 0.5\text{ m}$ are identical in both intervals, $W_1 = W_2$, so $\Delta K_1 = \Delta K_2$!

![Work as Area Under Force vs. Position Graphs](images/unit3_work_force_position.png)

# Unit 6.3: Angular Momentum and Angular Impulse

<a id="6.3.A.1"></a>
## Angular Momentum

1.  **Rigid System about a fixed axis:**
    $$L = I\omega$$
2.  **Point Object moving in a straight line** past a reference pivot at distance $r$ and angle $\theta$ between $\vec{r}$ and $\vec{v}$:
    $$L = rmv\sin\theta = r_{\perp} mv$$

## Interactive Diagram: Rigid-Body vs. Point-Particle Angular Momentum

Even a particle traveling in a **straight line** has nonzero angular momentum $L = r_{\perp} mv$ about any pivot not lying on its line of motion! Compare the spinning disk (left) with the point particle passing a pivot (right):

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-63",
      "type": "line",
      "x1": 310,
      "y1": 20,
      "x2": 310,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-rigid",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "Rigid System: L = I ω",
      "color": "#7c3aed"
    },
    {
      "id": "disk-63",
      "type": "circle",
      "cx": 155,
      "cy": 168,
      "r": 80,
      "color": "#7c3aed"
    },
    {
      "id": "spin-arc63",
      "type": "pen",
      "points": [[105, 80], [155, 65], [205, 80]],
      "color": "#16a34a",
      "strokeWidth": 2.6
    },
    {
      "id": "spin-tip63",
      "type": "vector",
      "x1": 122,
      "y1": 72,
      "x2": 95,
      "y2": 86,
      "color": "#16a34a"
    },
    {
      "id": "lbl-w63",
      "type": "label",
      "x": 135,
      "y": 60,
      "text": "ω (CCW)",
      "color": "#16a34a"
    },
    {
      "id": "lbl-l63",
      "type": "label",
      "x": 85,
      "y": 286,
      "text": "Fixed axis ⇒ L = I ω",
      "color": "#7c3aed"
    },
    {
      "id": "t-pt63",
      "type": "label",
      "x": 345,
      "y": 38,
      "text": "Point Mass in Straight Line: L = r_⊥ m v",
      "color": "#2563eb"
    },
    {
      "id": "path-line63",
      "type": "line",
      "x1": 340,
      "y1": 110,
      "x2": 690,
      "y2": 110,
      "dashed": true,
      "color": "#2563eb"
    },
    {
      "id": "mass-pt63",
      "type": "circle",
      "cx": 420,
      "cy": 110,
      "r": 14,
      "color": "#2563eb",
      "label": "m"
    },
    {
      "id": "v-pt63",
      "type": "vector",
      "x1": 434,
      "y1": 110,
      "x2": 565,
      "y2": 110,
      "color": "#16a34a",
      "label": "v (constant)"
    },
    {
      "id": "piv-pt63",
      "type": "circle",
      "cx": 585,
      "cy": 240,
      "r": 8,
      "color": "#d97706"
    },
    {
      "id": "lbl-piv63",
      "type": "label",
      "x": 545,
      "y": 272,
      "text": "Reference Pivot",
      "color": "#d97706"
    },
    {
      "id": "r-vec63",
      "type": "vector",
      "x1": 585,
      "y1": 240,
      "x2": 430,
      "y2": 120,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-r63",
      "type": "label",
      "x": 450,
      "y": 195,
      "text": "r",
      "color": "#7c3aed"
    },
    {
      "id": "rperp-63",
      "type": "line",
      "x1": 585,
      "y1": 110,
      "x2": 585,
      "y2": 240,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "lbl-rp63",
      "type": "label",
      "x": 598,
      "y": 182,
      "text": "r_⊥ = r sinθ",
      "color": "#dc2626"
    }
  ]
}
```

<a id="6.3.B.1"></a>
## Angular Impulse-Momentum Theorem

**Angular impulse** is the product of net torque and time interval $\Delta t$, and equals the change in angular momentum:

$$\text{angular impulse} = \tau_{\text{net}} \Delta t = \Delta L = L - L_0$$

$$\tau_{\text{net}} = \frac{\Delta L}{\Delta t} = I\frac{\Delta\omega}{\Delta t} = I\alpha$$

>[!CALLOUT] Graphs of Torque and Angular Momentum
> * **Slope** of an $L(t)$ graph = net external torque $\tau_{\text{net}}$.
> * **Area under** a $\tau(t)$ graph = angular impulse $\Delta L$.

![Angular Impulse as Area Under Torque vs. Time and Slope of Angular Momentum vs. Time](images/unit6_angular_impulse_graph.png)

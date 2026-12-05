# Unit 5.1: Rotational Kinematics

<a id="5.1.A.1"></a>
## Rigid Systems and Angular Variables

A **rigid system** holds its shape while rotating about a fixed axis, so different points on the system move in different directions and cannot be modeled as a single point object.

*   **Angular displacement ($\Delta\theta = \theta - \theta_0$):** angle in **radians** (clockwise or counterclockwise, with one chosen as positive).
*   **Average angular velocity:** $\omega_{\text{avg}} = \dfrac{\Delta\theta}{\Delta t}$ (rad/s).
*   **Average angular acceleration:** $\alpha_{\text{avg}} = \dfrac{\Delta\omega}{\Delta t}$ ($\text{rad/s}^2$).

## Interactive Diagram: Rigid Body Angular Variables ($\theta, \omega, \alpha$)

Inspect a rigid disk rotating counterclockwise about a fixed axle. Every point along the radial spoke sweeps through the same angular displacement $\Delta\theta = \theta - \theta_0$ in time $\Delta t$:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "disk-51",
      "type": "circle",
      "cx": 200,
      "cy": 170,
      "r": 112,
      "color": "#2563eb"
    },
    {
      "id": "axle-51",
      "type": "circle",
      "cx": 200,
      "cy": 170,
      "r": 8,
      "color": "#64748b"
    },
    {
      "id": "ref-0",
      "type": "line",
      "x1": 200,
      "y1": 170,
      "x2": 328,
      "y2": 170,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-t0",
      "type": "label",
      "x": 334,
      "y": 175,
      "text": "θ₀ = 0 (ref)",
      "color": "#64748b"
    },
    {
      "id": "spoke-t",
      "type": "line",
      "x1": 200,
      "y1": 170,
      "x2": 276,
      "y2": 87,
      "dashed": false,
      "color": "#7c3aed"
    },
    {
      "id": "pt-rim",
      "type": "circle",
      "cx": 276,
      "cy": 87,
      "r": 7,
      "color": "#7c3aed"
    },
    {
      "id": "dtheta-arc",
      "type": "pen",
      "points": [[258, 170], [255, 150], [248, 134], [238, 124]],
      "color": "#d97706",
      "strokeWidth": 2.8
    },
    {
      "id": "lbl-dtheta",
      "type": "label",
      "x": 262,
      "y": 146,
      "text": "Δθ (rad)",
      "color": "#d97706"
    },
    {
      "id": "ccw-arc",
      "type": "pen",
      "points": [[135, 50], [175, 36], [225, 38], [268, 56]],
      "color": "#16a34a",
      "strokeWidth": 2.6
    },
    {
      "id": "ccw-tip",
      "type": "vector",
      "x1": 155,
      "y1": 42,
      "x2": 122,
      "y2": 58,
      "color": "#16a34a"
    },
    {
      "id": "lbl-omega",
      "type": "label",
      "x": 142,
      "y": 28,
      "text": "ω (+CCW)",
      "color": "#16a34a"
    },
    {
      "id": "card-51",
      "type": "block",
      "x": 450,
      "y": 55,
      "w": 245,
      "h": 215,
      "color": "#7c3aed"
    },
    {
      "id": "c51-1",
      "type": "label",
      "x": 468,
      "y": 95,
      "text": "Rigid System Rules:",
      "color": "#7c3aed"
    },
    {
      "id": "c51-2",
      "type": "label",
      "x": 468,
      "y": 135,
      "text": "• Same Δθ for all points",
      "color": "#2563eb"
    },
    {
      "id": "c51-3",
      "type": "label",
      "x": 468,
      "y": 175,
      "text": "• ω = Δθ / Δt (rad/s)",
      "color": "#16a34a"
    },
    {
      "id": "c51-4",
      "type": "label",
      "x": 468,
      "y": 215,
      "text": "• α = Δω / Δt (rad/s²)",
      "color": "#dc2626"
    },
    {
      "id": "c51-5",
      "type": "label",
      "x": 468,
      "y": 250,
      "text": "• 1 rev = 2π rad",
      "color": "#64748b"
    }
  ]
}
```

<a id="5.1.A.4"></a>
## Rotational Kinematic Equations (Constant $\alpha$)

| Linear Equation (1D) | Rotational Analog |
| :--- | :--- |
| $v_x = v_{x0} + a_x t$ | $\omega = \omega_0 + \alpha t$ |
| $x = x_0 + v_{x0} t + \frac{1}{2} a_x t^2$ | $\theta = \theta_0 + \omega_0 t + \frac{1}{2}\alpha t^2$ |
| $v_x^2 = v_{x0}^2 + 2 a_x \Delta x$ | $\omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0)$ |

Just as in 1D motion, slopes and areas of $\theta(t)$, $\omega(t)$, and $\alpha(t)$ graphs relate the three quantities.

# Unit 6.4: Conservation of Angular Momentum

<a id="6.4.A.1"></a>
## Zero Net External Torque

Total angular momentum of a system is conserved in all interactions, and remains **constant** inside a chosen system whenever the **net external torque** on that system is zero ($\sum \tau_{\text{ext}} = 0$):

$$L_i = L_f \implies I_i \omega_i = I_f \omega_f$$

<a id="6.4.A.2"></a>
## Changing Shape (Nonrigid Systems)

If a spinning ice skater pulls their arms inward, no external torque acts about the spin axis, so $L = I\omega$ stays constant. Decreasing $I$ forces angular speed $\omega$ to **increase**!

**Worked Example: Skater Pulling Arms In**
A skater spins at $\omega_i = 2.0\text{ rad/s}$ with $I_i = 4.5\text{ kg}\cdot\text{m}^2$, then pulls their arms in so $I_f = 1.5\text{ kg}\cdot\text{m}^2$.

$$\omega_f = \frac{I_i \omega_i}{I_f} = \frac{(4.5)(2.0)}{1.5} = 6.0\text{ rad/s}$$

Note that rotational kinetic energy $K_{\text{rot}} = \frac{1}{2}I\omega^2$ actually **increases** because the skater's muscles do internal work pulling the arms inward!

## Interactive Diagram: Conservation of Angular Momentum ($I_i\omega_i = I_f\omega_f$)

Compare the skater with arms extended (left) vs. arms pulled inward (right): angular momentum $L = 9.0\text{ kg}\cdot\text{m}^2/\text{s}$ stays **constant**, while shrinking $I$ by $3\times$ triples both $\omega$ and $K_{\text{rot}}$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "t-bef64",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "BEFORE: Arms Out (Large I)",
      "color": "#2563eb"
    },
    {
      "id": "ax-l",
      "type": "line",
      "x1": 165,
      "y1": 55,
      "x2": 165,
      "y2": 225,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "body-l",
      "type": "block",
      "x": 143,
      "y": 115,
      "w": 44,
      "h": 76,
      "color": "#2563eb"
    },
    {
      "id": "arms-l",
      "type": "line",
      "x1": 65,
      "y1": 135,
      "x2": 265,
      "y2": 135,
      "dashed": false,
      "color": "#2563eb"
    },
    {
      "id": "hand-ll",
      "type": "circle",
      "cx": 65,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "hand-lr",
      "type": "circle",
      "cx": 265,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "stat-l1",
      "type": "label",
      "x": 52,
      "y": 258,
      "text": "I_i = 4.5,  ω_i = 2.0 rad/s",
      "color": "#2563eb"
    },
    {
      "id": "stat-l2",
      "type": "label",
      "x": 52,
      "y": 292,
      "text": "L = 9.0   |   K_rot = 9.0 J",
      "color": "#64748b"
    },
    {
      "id": "arrow-mid64",
      "type": "vector",
      "x1": 300,
      "y1": 150,
      "x2": 420,
      "y2": 150,
      "color": "#16a34a"
    },
    {
      "id": "mid-lbl1",
      "type": "label",
      "x": 295,
      "y": 125,
      "text": "Pull Arms In",
      "color": "#16a34a"
    },
    {
      "id": "mid-lbl2",
      "type": "label",
      "x": 302,
      "y": 178,
      "text": "(Στ_ext = 0)",
      "color": "#16a34a"
    },
    {
      "id": "t-aft64",
      "type": "label",
      "x": 465,
      "y": 38,
      "text": "AFTER: Arms In (Small I)",
      "color": "#dc2626"
    },
    {
      "id": "ax-r",
      "type": "line",
      "x1": 565,
      "y1": 55,
      "x2": 565,
      "y2": 225,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "body-r",
      "type": "block",
      "x": 543,
      "y": 115,
      "w": 44,
      "h": 76,
      "color": "#dc2626"
    },
    {
      "id": "hand-rl",
      "type": "circle",
      "cx": 528,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "hand-rr",
      "type": "circle",
      "cx": 602,
      "cy": 135,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "fast-arc",
      "type": "pen",
      "points": [[510, 82], [565, 68], [620, 82]],
      "color": "#dc2626",
      "strokeWidth": 2.8
    },
    {
      "id": "fast-tip",
      "type": "vector",
      "x1": 598,
      "y1": 74,
      "x2": 626,
      "y2": 86,
      "color": "#dc2626"
    },
    {
      "id": "stat-r1",
      "type": "label",
      "x": 418,
      "y": 258,
      "text": "I_f = 1.5, ω_f = 6.0 rad/s (3×!)",
      "color": "#dc2626"
    },
    {
      "id": "stat-r2",
      "type": "label",
      "x": 418,
      "y": 292,
      "text": "L = 9.0 (const) | K_rot = 27 J",
      "color": "#7c3aed"
    }
  ]
}
```

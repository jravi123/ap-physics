# Unit 5.5: Rotational Equilibrium and Newton's First Law

<a id="5.5.A.1"></a>
## Rotational Equilibrium

A rigid system is in **rotational equilibrium** (constant angular velocity $\omega$, including $\omega = 0$) when the net torque exerted on it about any chosen pivot is zero:

$$\sum \tau_i = 0$$

>[!CALLOUT] Independent Equilibria
> A system can be in **rotational equilibrium** ($\sum \tau = 0$) without being in **translational equilibrium** ($\sum \vec{F} \neq 0$), and vice versa! Static equilibrium requires **both** $\sum \vec{F} = 0$ and $\sum \tau = 0$.

**Worked Example: Balancing a Seesaw**
A $30\text{ kg}$ child sits $2.0\text{ m}$ left of a fulcrum. Where must a $40\text{ kg}$ child sit on the right to balance?

$$\tau_{\text{CCW}} = \tau_{\text{CW}} \implies (30g)(2.0) = (40g)(r) \implies r = 1.5\text{ m}$$

## Interactive Force Diagram: Balanced Seesaw ($\sum\tau = 0$ and $\sum F = 0$)

Inspect the worked example below: the heavier $40\text{ kg}$ child sits closer ($1.5\text{ m}$) so the clockwise and counterclockwise torques balance exactly, while the fulcrum supplies upward normal force $F_N = 70g$ for translational equilibrium:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 330,
  "showGrid": true,
  "elements": [
    {
      "id": "ground-55",
      "type": "line",
      "x1": 60,
      "y1": 275,
      "x2": 660,
      "y2": 275,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fulc-l",
      "type": "line",
      "x1": 380,
      "y1": 185,
      "x2": 345,
      "y2": 275,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "fulc-r",
      "type": "line",
      "x1": 380,
      "y1": 185,
      "x2": 415,
      "y2": 275,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "plank-55",
      "type": "block",
      "x": 100,
      "y": 165,
      "w": 520,
      "h": 20,
      "color": "#64748b"
    },
    {
      "id": "child1",
      "type": "block",
      "x": 115,
      "y": 105,
      "w": 74,
      "h": 60,
      "color": "#2563eb",
      "label": "30 kg"
    },
    {
      "id": "child2",
      "type": "block",
      "x": 515,
      "y": 95,
      "w": 84,
      "h": 70,
      "color": "#0d9488",
      "label": "40 kg"
    },
    {
      "id": "w1-vec",
      "type": "vector",
      "x1": 152,
      "y1": 185,
      "x2": 152,
      "y2": 265,
      "color": "#2563eb",
      "label": "30g (CCW)"
    },
    {
      "id": "w2-vec",
      "type": "vector",
      "x1": 557,
      "y1": 185,
      "x2": 557,
      "y2": 272,
      "color": "#0d9488",
      "label": "40g (CW)"
    },
    {
      "id": "fn-fulc",
      "type": "vector",
      "x1": 380,
      "y1": 165,
      "x2": 380,
      "y2": 65,
      "color": "#16a34a",
      "label": "F_N = 70g (τ = 0)"
    },
    {
      "id": "arm1",
      "type": "line",
      "x1": 152,
      "y1": 150,
      "x2": 380,
      "y2": 150,
      "dashed": true,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-r1",
      "type": "label",
      "x": 230,
      "y": 140,
      "text": "r₁ = 2.0 m",
      "color": "#7c3aed"
    },
    {
      "id": "arm2",
      "type": "line",
      "x1": 380,
      "y1": 150,
      "x2": 557,
      "y2": 150,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "lbl-r2",
      "type": "label",
      "x": 425,
      "y": 140,
      "text": "r₂ = 1.5 m",
      "color": "#dc2626"
    },
    {
      "id": "eq-note55",
      "type": "label",
      "x": 165,
      "y": 310,
      "text": "τ_CCW = (30g)(2.0) = 60g  =  (40g)(1.5) = τ_CW",
      "color": "#16a34a"
    }
  ]
}
```

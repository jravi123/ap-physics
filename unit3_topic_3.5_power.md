# Unit 3.5: Power

<a id="3.5.A.1"></a>
## Rate of Energy Transfer

**Power** ($P$) is the rate at which energy is transferred into, out of, or converted within a system (measured in Watts, $1\text{ W} = 1\text{ J/s}$):

$$P_{\text{avg}} = \frac{\Delta E}{\Delta t} = \frac{W}{\Delta t}$$

For an object moving at velocity $v$ while acted upon by a constant force $F$ at angle $\theta$ to the velocity, **instantaneous power** is:

$$P_{\text{inst}} = F_{\parallel} v = Fv\cos\theta$$

**Worked Example: Lifting at Constant Speed**
A crane lifts a $500\text{ kg}$ steel beam straight upward at a constant speed of $v = 1.5\text{ m/s}$.
Since acceleration is zero, $F_{\text{cable}} = mg = (500)(9.8) = 4900\text{ N}$ upward ($\theta = 0^\circ$):

$$P_{\text{inst}} = F v = (4900\text{ N})(1.5\text{ m/s}) = 7350\text{ W} = 7.35\text{ kW}$$

## Interactive Diagram: Crane Lifting at Constant Velocity ($P = Fv\cos\theta$)

Because velocity is constant ($a = 0$), upward cable tension equals the beam's weight ($F_{\text{cable}} = 4900\text{ N}$). Since $\vec{F}_{\text{cable}}$ and $\vec{v}$ both point straight up ($\theta = 0^\circ$), $\cos 0^\circ = 1$ and the crane delivers $P = 7.35\text{ kW}$ continuously:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "boom-35",
      "type": "line",
      "x1": 160,
      "y1": 35,
      "x2": 520,
      "y2": 35,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "cable-35",
      "type": "line",
      "x1": 300,
      "y1": 35,
      "x2": 300,
      "y2": 150,
      "dashed": false,
      "color": "#d97706"
    },
    {
      "id": "beam-35",
      "type": "block",
      "x": 220,
      "y": 150,
      "w": 160,
      "h": 54,
      "color": "#64748b",
      "label": "Beam: m = 500 kg"
    },
    {
      "id": "fcable-vec",
      "type": "vector",
      "x1": 300,
      "y1": 150,
      "x2": 300,
      "y2": 55,
      "color": "#16a34a",
      "label": "F_cable = 4900 N"
    },
    {
      "id": "mg-vec35",
      "type": "vector",
      "x1": 300,
      "y1": 204,
      "x2": 300,
      "y2": 298,
      "color": "#2563eb",
      "label": "mg = 4900 N"
    },
    {
      "id": "vel-vec35",
      "type": "vector",
      "x1": 465,
      "y1": 215,
      "x2": 465,
      "y2": 100,
      "color": "#7c3aed",
      "label": "v = 1.5 m/s (const)"
    },
    {
      "id": "pwr-card",
      "type": "block",
      "x": 450,
      "y": 238,
      "w": 240,
      "h": 58,
      "color": "#d97706",
      "label": "P = Fv = 7.35 kW (θ = 0°)"
    }
  ]
}
```

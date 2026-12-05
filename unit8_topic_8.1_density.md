# Unit 8.1: Internal Structure and Density

<a id="8.1.A.1"></a>
## Properties of Fluids and Density

A **fluid** (liquid or gas) is a substance with no fixed shape that flows to conform to its container. Fluids are characterized by **density** ($\rho$), the ratio of mass to volume:

$$\rho = \frac{m}{V}$$

Standard SI units for density are $\text{kg/m}^3$ (for water, $\rho_{\text{water}} \approx 1000\text{ kg/m}^3$).

>[!CALLOUT] Ideal Fluid Assumption (Boundary Statement)
> Unless otherwise stated on the AP Physics 1 Exam, fluids are modeled as **ideal**: incompressible (constant density $\rho$) and zero viscosity (no internal fluid friction).

## Interactive Diagram: Comparing Densities for Identical Volumes ($\rho = m / V$)

Three cubes of the exact same volume ($V = 1.0\text{ m}^3$) contain very different masses depending on their internal molecular packing — notice how higher density $\rho$ means greater mass and weight per unit volume:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 310,
  "showGrid": true,
  "elements": [
    {
      "id": "t-81",
      "type": "label",
      "x": 110,
      "y": 38,
      "text": "Same Volume (V = 1.0 m³), Different Mass ⇒ Different Density ρ = m/V",
      "color": "#64748b"
    },
    {
      "id": "cube-wood",
      "type": "block",
      "x": 50,
      "y": 75,
      "w": 168,
      "h": 115,
      "color": "#d97706",
      "label": "Oak Wood: 600 kg"
    },
    {
      "id": "lbl-wood",
      "type": "label",
      "x": 62,
      "y": 218,
      "text": "ρ = 600 kg/m³",
      "color": "#d97706"
    },
    {
      "id": "lbl-wood2",
      "type": "label",
      "x": 62,
      "y": 244,
      "text": "(< water → floats)",
      "color": "#16a34a"
    },
    {
      "id": "cube-water",
      "type": "block",
      "x": 285,
      "y": 75,
      "w": 150,
      "h": 115,
      "color": "#2563eb",
      "label": "Water: 1000 kg"
    },
    {
      "id": "lbl-water",
      "type": "label",
      "x": 282,
      "y": 218,
      "text": "ρ = 1000 kg/m³",
      "color": "#2563eb"
    },
    {
      "id": "lbl-water2",
      "type": "label",
      "x": 282,
      "y": 244,
      "text": "(reference fluid)",
      "color": "#64748b"
    },
    {
      "id": "cube-iron",
      "type": "block",
      "x": 505,
      "y": 75,
      "w": 150,
      "h": 115,
      "color": "#7c3aed",
      "label": "Iron: 7800 kg"
    },
    {
      "id": "lbl-iron",
      "type": "label",
      "x": 502,
      "y": 218,
      "text": "ρ = 7800 kg/m³",
      "color": "#7c3aed"
    },
    {
      "id": "lbl-iron2",
      "type": "label",
      "x": 502,
      "y": 244,
      "text": "(> water → sinks)",
      "color": "#dc2626"
    },
    {
      "id": "foot-81",
      "type": "label",
      "x": 110,
      "y": 290,
      "text": "Ideal Fluid: Incompressible (const ρ) & Zero Viscosity",
      "color": "#0d9488"
    }
  ]
}
```

# Unit 5.3: Torque

<a id="5.3.A.1"></a>
## Torque and Force Diagrams

**Torque** ($\tau$) measures how effectively a force causes a rigid system to rotate about a pivot axis. Only the force component perpendicular to the position vector $\vec{r}$ produces torque:

$$\tau = r F_{\perp} = r F \sin\theta$$

Equivalently, $\tau = r_{\perp} F$, where the **lever arm** $r_{\perp}$ is the perpendicular distance from the pivot to the line of action of the force.

>[!CALLOUT] Force Diagrams vs. Free-Body Diagrams
> * In a **free-body diagram**, all forces start on a single dot (for translational motion).
> * In a **force diagram** (for torque), each arrow is drawn **at the exact point on the rigid body** where the force is applied relative to the pivot!

>[!CALLOUT] Boundary Statement
> AP Physics 1 expects you to describe torque directions as **clockwise** or **counterclockwise** about a given axis (3D right-hand-rule torque vectors are beyond the scope of the exam).

## Interactive Force Diagram: Lever Arm & Perpendicular Force ($\tau = r F_\perp = r_\perp F$)

Unlike a point-mass FBD, a **force diagram** shows exactly *where* force $\vec{F}$ acts on the rigid beam relative to the pivot. Try dragging $\vec{F}$ closer to the pivot or changing its angle $\theta$ to see why perpendicular pulls at maximum $r$ maximize torque!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "beam-53",
      "type": "block",
      "x": 140,
      "y": 175,
      "w": 360,
      "h": 28,
      "color": "#64748b",
      "label": "Rigid Beam / Wrench"
    },
    {
      "id": "pivot-53",
      "type": "circle",
      "cx": 155,
      "cy": 189,
      "r": 12,
      "color": "#d97706"
    },
    {
      "id": "lbl-piv",
      "type": "label",
      "x": 115,
      "y": 232,
      "text": "Pivot Axis",
      "color": "#d97706"
    },
    {
      "id": "r-vec",
      "type": "vector",
      "x1": 155,
      "y1": 218,
      "x2": 465,
      "y2": 218,
      "color": "#7c3aed"
    },
    {
      "id": "lbl-r53",
      "type": "label",
      "x": 275,
      "y": 242,
      "text": "r (distance from pivot)",
      "color": "#7c3aed"
    },
    {
      "id": "f-app53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 585,
      "y2": 65,
      "color": "#dc2626",
      "label": "F (at angle θ)"
    },
    {
      "id": "f-perp53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 465,
      "y2": 65,
      "color": "#16a34a"
    },
    {
      "id": "lbl-fperp53",
      "type": "label",
      "x": 205,
      "y": 106,
      "text": "F_⊥ = F sinθ (causes CCW τ)",
      "color": "#16a34a"
    },
    {
      "id": "f-par53",
      "type": "vector",
      "x1": 465,
      "y1": 175,
      "x2": 585,
      "y2": 175,
      "color": "#64748b",
      "label": "F_∥ (τ = 0)"
    },
    {
      "id": "loa-line",
      "type": "line",
      "x1": 285,
      "y1": 340,
      "x2": 585,
      "y2": 65,
      "dashed": true,
      "color": "#dc2626"
    },
    {
      "id": "r-perp-line",
      "type": "line",
      "x1": 155,
      "y1": 189,
      "x2": 291,
      "y2": 334,
      "dashed": true,
      "color": "#2563eb"
    },
    {
      "id": "lbl-rperp",
      "type": "label",
      "x": 30,
      "y": 318,
      "text": "Lever Arm r_⊥ = r sinθ (⊥ to line of action)",
      "color": "#2563eb"
    }
  ]
}
```

# Unit 1.1: Scalars and Vectors in One Dimension

<a id="1.1.A.1"></a>
## Scalars vs. Vectors

Every physical quantity you measure in AP Physics 1 falls into one of two categories:

```mermaid
flowchart TD
    Q["Physical Quantity"] --> S["Scalar (Magnitude only)"]
    Q --> V["Vector (Magnitude + Direction)"]
    S --> S1["Distance, Speed, Mass, Time, Energy"]
    V --> V1["Position, Displacement, Velocity, Acceleration, Force"]
    classDef term fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    classDef act fill:#f3e8ff,stroke:#7e22ce,color:#3b0764,stroke-width:1.8px
    classDef yes fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.8px
    class Q term
    class S,V act
    class S1,V1 yes
```

*   **Scalars** are completely described by a numerical magnitude (with units), such as `5 m` of distance or `12 m/s` of speed.
*   **Vectors** require both magnitude and direction, such as a velocity of `12 m/s east` or a displacement of `-4.0 m` along the x-axis.

>[!CALLOUT] Essential Knowledge 1.1.A
> Scalars have magnitude only; vectors have both magnitude and direction. Visually, vectors are drawn as arrows whose length is proportional to magnitude and whose arrowhead points in the direction of the quantity.

<a id="1.1.A.3"></a>
## Vector Notation in One Dimension

In full vector notation, vectors carry an arrow above the symbol:

$$\vec{v} = \vec{v}_0 + \vec{a}t$$

Along a single coordinate axis (such as the $x$-axis), vector arrows are not required because the **sign** (`+` or `-`) completely specifies the direction of that component:

$$v_x = v_{x0} + a_x t$$

<a id="1.1.B.1"></a>
## Vector Sums in One Dimension

When adding vectors along one dimension, choose a positive direction (for example, right or up is `+`). Any vector pointing in the opposite direction is assigned a negative value.

**Worked Example: 1D Vector Sum**
A runner jogs $+40\text{ m}$ east, then turns around and jogs $15\text{ m}$ west.
*   **Total distance traveled (scalar):** $40\text{ m} + 15\text{ m} = 55\text{ m}$
*   **Net displacement (vector):** $\Delta x = (+40\text{ m}) + (-15\text{ m}) = +25\text{ m}$ (25 m east)

Try drawing and labeling two opposing 1D vectors on the interactive canvas below:

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 270,
  "showGrid": true,
  "elements": [
    {
      "id": "axis-1d",
      "type": "line",
      "x1": 60,
      "y1": 130,
      "x2": 660,
      "y2": 130,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "mark-start",
      "type": "line",
      "x1": 140,
      "y1": 70,
      "x2": 140,
      "y2": 235,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "mark-end",
      "type": "line",
      "x1": 340,
      "y1": 130,
      "x2": 340,
      "y2": 235,
      "dashed": true,
      "color": "#16a34a"
    },
    {
      "id": "lbl-zero",
      "type": "label",
      "x": 118,
      "y": 252,
      "text": "x₀ = 0 m",
      "color": "#64748b"
    },
    {
      "id": "lbl-final",
      "type": "label",
      "x": 312,
      "y": 252,
      "text": "x = +25 m",
      "color": "#16a34a"
    },
    {
      "id": "lbl-turn",
      "type": "label",
      "x": 472,
      "y": 115,
      "text": "Turnaround (+40 m)",
      "color": "#2563eb"
    },
    {
      "id": "v-east",
      "type": "vector",
      "x1": 140,
      "y1": 95,
      "x2": 460,
      "y2": 95,
      "color": "#2563eb",
      "label": "+40 m (east)"
    },
    {
      "id": "v-west",
      "type": "vector",
      "x1": 460,
      "y1": 155,
      "x2": 340,
      "y2": 155,
      "color": "#dc2626",
      "label": "-15 m (west)"
    },
    {
      "id": "v-net",
      "type": "vector",
      "x1": 140,
      "y1": 210,
      "x2": 340,
      "y2": 210,
      "color": "#16a34a",
      "label": "Δx = +25 m (net)"
    }
  ]
}
```

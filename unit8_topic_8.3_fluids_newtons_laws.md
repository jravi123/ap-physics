# Unit 8.3: Fluids and Newton's Laws

<a id="8.3.A.1"></a>
## Buoyant Force and Archimedes' Principle

Because fluid pressure increases with depth, the upward fluid pressure on the bottom of a submerged object exceeds the downward pressure on the top, creating an upward **buoyant force** ($F_b$).

By Archimedes' Principle, the magnitude of the buoyant force equals the **weight of the fluid displaced** by the submerged volume $V$:

$$F_b = \rho_{\text{fluid}} V_{\text{submerged}} g$$

```mermaid
flowchart TD
    B{"Compare Object Density (rho_obj) vs Fluid Density (rho_f)"} -->|"rho_obj < rho_f"| F["Floats partially submerged: F_b = m_obj g"]
    B -->|"rho_obj = rho_f"| N["Neutrally buoyant: remains suspended"]
    B -->|"rho_obj > rho_f"| S["Sinks to bottom: F_b + F_N = m_obj g"]
    classDef cond fill:#fef3c7,stroke:#d97706,color:#78350f,stroke-width:2px
    classDef yes fill:#dcfce7,stroke:#16a34a,color:#14532d,stroke-width:1.8px
    classDef act fill:#f3e8ff,stroke:#7e22ce,color:#3b0764,stroke-width:1.8px
    classDef no fill:#ffe4e6,stroke:#e11d48,color:#881337,stroke-width:1.8px
    class B cond
    class F yes
    class N act
    class S no
```

**Worked Example: Switching from Water to Oil**
A rock sits completely submerged at the bottom of a cup of water, experiencing upward buoyant force $F_0 = \rho_{\text{water}} V g$. If water is replaced by oil of density $\frac{3}{4}\rho_{\text{water}}$, the rock displaces the same volume $V$, so the new buoyant force is $\frac{3}{4}F_0$.

## Interactive Diagram: Origin of Buoyancy & Submerged vs. Floating FBDs

On the left, deeper fluid exerts greater upward pressure on the block's bottom than downward pressure on its top, producing net upward buoyant force $F_b = \rho_{\text{fluid}} V_{\text{sub}} g$. On the right, compare the FBDs for floating ($\rho_{\text{obj}} < \rho_f$) vs. resting on the bottom ($\rho_{\text{obj}} > \rho_f$):

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "div-83",
      "type": "line",
      "x1": 340,
      "y1": 20,
      "x2": 340,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-pres83",
      "type": "label",
      "x": 30,
      "y": 36,
      "text": "Why Buoyancy Exists (P_bot > P_top)",
      "color": "#2563eb"
    },
    {
      "id": "water-box",
      "type": "block",
      "x": 45,
      "y": 65,
      "w": 265,
      "h": 240,
      "color": "#0d9488"
    },
    {
      "id": "sub-blk",
      "type": "block",
      "x": 125,
      "y": 135,
      "w": 105,
      "h": 85,
      "color": "#7c3aed",
      "label": "Submerged"
    },
    {
      "id": "p-top",
      "type": "vector",
      "x1": 177,
      "y1": 85,
      "x2": 177,
      "y2": 132,
      "color": "#d97706",
      "label": "F_top (small)"
    },
    {
      "id": "p-bot",
      "type": "vector",
      "x1": 177,
      "y1": 298,
      "x2": 177,
      "y2": 223,
      "color": "#16a34a",
      "label": "F_bot (LARGE!)"
    },
    {
      "id": "t-fbd83",
      "type": "label",
      "x": 380,
      "y": 36,
      "text": "Floating vs. Sinking FBDs",
      "color": "#16a34a"
    },
    {
      "id": "float-blk",
      "type": "block",
      "x": 390,
      "y": 140,
      "w": 90,
      "h": 58,
      "color": "#d97706",
      "label": "Floats"
    },
    {
      "id": "fb-fl",
      "type": "vector",
      "x1": 435,
      "y1": 140,
      "x2": 435,
      "y2": 62,
      "color": "#16a34a",
      "label": "F_b = mg"
    },
    {
      "id": "mg-fl",
      "type": "vector",
      "x1": 435,
      "y1": 198,
      "x2": 435,
      "y2": 276,
      "color": "#2563eb",
      "label": "mg"
    },
    {
      "id": "sink-blk",
      "type": "block",
      "x": 565,
      "y": 165,
      "w": 90,
      "h": 58,
      "color": "#7c3aed",
      "label": "Sinks"
    },
    {
      "id": "tank-bot",
      "type": "line",
      "x1": 545,
      "y1": 223,
      "x2": 675,
      "y2": 223,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fb-sk",
      "type": "vector",
      "x1": 595,
      "y1": 165,
      "x2": 595,
      "y2": 100,
      "color": "#16a34a"
    },
    {
      "id": "fn-sk",
      "type": "vector",
      "x1": 625,
      "y1": 165,
      "x2": 625,
      "y2": 115,
      "color": "#d97706",
      "label": "F_N"
    },
    {
      "id": "lbl-fbsk",
      "type": "label",
      "x": 565,
      "y": 88,
      "text": "F_b",
      "color": "#16a34a"
    },
    {
      "id": "mg-sk",
      "type": "vector",
      "x1": 610,
      "y1": 223,
      "x2": 610,
      "y2": 310,
      "color": "#2563eb"
    },
    {
      "id": "lbl-mgsk",
      "type": "label",
      "x": 495,
      "y": 328,
      "text": "mg = F_b + F_N",
      "color": "#2563eb"
    }
  ]
}
```

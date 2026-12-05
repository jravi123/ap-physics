# Unit 2.2: Forces and Free-Body Diagrams

<a id="2.2.A.1"></a>
## Forces as Interactions

A **force** is a vector interaction between two objects or systems. An object cannot exert a net force on itself. Contact forces (normal, friction, tension) are macroscopic results of interatomic electric forces between touching surfaces.

<a id="2.2.B.1"></a>
## Free-Body Diagrams (FBDs)

A **free-body diagram** isolates a single object or system (drawn as a dot representing its center of mass) and shows **every external force exerted on it by the environment**:

1.  Each force arrow originates on the dot and points in the direction of the force.
2.  Arrow lengths represent relative magnitudes.
3.  Two forces in the same direction are drawn **side by side**, not overlapping.

>[!CALLOUT] AP Exam FBD Rule (Boundary Statement)
> On AP Physics 1 free-body diagrams, draw **only the actual forces** exerted on the object, **never force components**! Do not draw $mg\sin\theta$ and $mg\cos\theta$ on an official FBD; draw $F_g = mg$ straight down.

## Interactive FBD Practice

Inspect the free-body diagram below (block pulled to the right on a surface). Use the **Vector** tool to add a kinetic friction arrow pointing left from the block.

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 300,
  "showGrid": true,
  "elements": [
    {
      "id": "fbd-surface",
      "type": "line",
      "x1": 100,
      "y1": 210,
      "x2": 620,
      "y2": 210,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "fbd-dot",
      "type": "circle",
      "cx": 360,
      "cy": 160,
      "r": 22,
      "color": "#334155",
      "label": "m"
    },
    {
      "id": "fbd-fg",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 360,
      "y2": 270,
      "color": "#2563eb",
      "label": "Fg"
    },
    {
      "id": "fbd-fn",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 360,
      "y2": 50,
      "color": "#16a34a",
      "label": "FN"
    },
    {
      "id": "fbd-ft",
      "type": "vector",
      "x1": 360,
      "y1": 160,
      "x2": 480,
      "y2": 160,
      "color": "#dc2626",
      "label": "F_app"
    }
  ]
}
```

### AP Exam FBD Example: Block at Rest on an Inclined Plane

Notice that on an inclined plane FBD, **only the three actual forces** ($F_g$ straight down, $F_N$ perpendicular to the surface, and $f_s$ up the ramp) are drawn — never split $F_g$ into $mg\sin\theta$ and $mg\cos\theta$ on an official AP FBD!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "ramp-22",
      "type": "incline",
      "x": 180,
      "y": 140,
      "base": 360,
      "height": 150,
      "color": "#64748b",
      "label": "θ"
    },
    {
      "id": "blk-dot",
      "type": "circle",
      "cx": 360,
      "cy": 200,
      "r": 16,
      "color": "#7c3aed"
    },
    {
      "id": "fg-inc",
      "type": "vector",
      "x1": 360,
      "y1": 200,
      "x2": 360,
      "y2": 308,
      "color": "#2563eb",
      "label": "F_g = mg (straight down)"
    },
    {
      "id": "fn-inc",
      "type": "vector",
      "x1": 360,
      "y1": 200,
      "x2": 408,
      "y2": 85,
      "color": "#16a34a",
      "label": "F_N (⊥ to ramp)"
    },
    {
      "id": "fs-inc",
      "type": "vector",
      "x1": 360,
      "y1": 200,
      "x2": 265,
      "y2": 160,
      "color": "#dc2626"
    },
    {
      "id": "fs-lbl",
      "type": "label",
      "x": 120,
      "y": 148,
      "text": "f_s (up ramp)",
      "color": "#dc2626"
    },
    {
      "id": "ap-rule",
      "type": "label",
      "x": 38,
      "y": 42,
      "text": "AP FBD Rule: Real forces only — do NOT draw mg sinθ / mg cosθ!",
      "color": "#d97706"
    }
  ]
}
```

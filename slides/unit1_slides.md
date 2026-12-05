# Unit 1: Kinematics
## AP Physics 1 — Describing Motion in 1D & 2D

* **1.1** Scalars vs. Vectors in One Dimension
* **1.2** Displacement, Velocity & Acceleration
* **1.3** Representing Motion with Graphs ($x$-$t$, $v$-$t$, $a$-$t$)
* **1.4** Reference Frames & Relative Velocity
* **1.5** 2D Vectors & Projectile Motion

> **Big Idea:** Motion is completely determined by choosing a coordinate axis, tracking slope & area relationships across motion graphs, and decoupling horizontal and vertical components.

---

## 1.1 Scalars vs. Vectors

* **Scalar:** Magnitude only — distance, speed, mass, time, energy (never negative for speed/distance).
* **Vector:** Magnitude **and** direction — displacement ($\Delta\vec{x}$), velocity ($\vec{v}$), acceleration ($\vec{a}$).
* On a 1D number line, the algebraic sign ($+$ or $-$) encodes direction.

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

---

## 1.2 Displacement, Velocity & Acceleration

$$\vec{v}_{\text{avg}} = \frac{\Delta \vec{x}}{\Delta t}, \qquad \vec{a}_{\text{avg}} = \frac{\Delta \vec{v}}{\Delta t}$$

* **Speeding up:** $\vec{v}$ and $\vec{a}$ point in the **same** direction (same sign).
* **Slowing down:** $\vec{v}$ and $\vec{a}$ point in **opposite** directions (opposite signs).
* **Negative acceleration $\neq$ slowing down** — an object moving left ($v < 0$) with $a < 0$ speeds up!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 340,
  "showGrid": true,
  "elements": [
    {
      "id": "divider",
      "type": "line",
      "x1": 280,
      "y1": 20,
      "x2": 280,
      "y2": 320,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "track-title",
      "type": "label",
      "x": 45,
      "y": 40,
      "text": "1 Full Lap: d = 400 m",
      "color": "#2563eb"
    },
    {
      "id": "track-circle",
      "type": "circle",
      "cx": 140,
      "cy": 165,
      "r": 74,
      "color": "#2563eb"
    },
    {
      "id": "start-dot",
      "type": "circle",
      "cx": 140,
      "cy": 91,
      "r": 7,
      "color": "#16a34a"
    },
    {
      "id": "start-lbl",
      "type": "label",
      "x": 75,
      "y": 78,
      "text": "Start = Finish",
      "color": "#16a34a"
    },
    {
      "id": "disp-zero",
      "type": "label",
      "x": 65,
      "y": 275,
      "text": "Net Δx = x - x₀ = 0 m",
      "color": "#dc2626"
    },
    {
      "id": "case1-title",
      "type": "label",
      "x": 310,
      "y": 42,
      "text": "1. Speeding Up (v and a same direction)",
      "color": "#16a34a"
    },
    {
      "id": "c1-v",
      "type": "vector",
      "x1": 320,
      "y1": 80,
      "x2": 450,
      "y2": 80,
      "color": "#2563eb",
      "label": "v"
    },
    {
      "id": "c1-a",
      "type": "vector",
      "x1": 500,
      "y1": 80,
      "x2": 600,
      "y2": 80,
      "color": "#dc2626",
      "label": "a"
    },
    {
      "id": "case2-title",
      "type": "label",
      "x": 310,
      "y": 145,
      "text": "2. Slowing Down (v and a opposite)",
      "color": "#d97706"
    },
    {
      "id": "c2-v",
      "type": "vector",
      "x1": 320,
      "y1": 185,
      "x2": 450,
      "y2": 185,
      "color": "#2563eb",
      "label": "v"
    },
    {
      "id": "c2-a",
      "type": "vector",
      "x1": 600,
      "y1": 185,
      "x2": 500,
      "y2": 185,
      "color": "#dc2626",
      "label": "a"
    },
    {
      "id": "case3-title",
      "type": "label",
      "x": 310,
      "y": 245,
      "text": "3. Turning at Constant Speed (a ⊥ v)",
      "color": "#7c3aed"
    },
    {
      "id": "c3-obj",
      "type": "circle",
      "cx": 380,
      "cy": 300,
      "r": 14,
      "color": "#64748b"
    },
    {
      "id": "c3-v",
      "type": "vector",
      "x1": 394,
      "y1": 300,
      "x2": 520,
      "y2": 300,
      "color": "#2563eb",
      "label": "v (tangent)"
    },
    {
      "id": "c3-a",
      "type": "vector",
      "x1": 380,
      "y1": 286,
      "x2": 380,
      "y2": 255,
      "color": "#dc2626"
    },
    {
      "id": "c3-a-lbl",
      "type": "label",
      "x": 392,
      "y": 274,
      "text": "a_c (inward)",
      "color": "#dc2626"
    }
  ]
}
```

---

## Constant-Acceleration Kinematic Equations

Valid **only** when acceleration $a$ is constant over the time interval:

$$v_x = v_{x0} + a_x t$$

$$x = x_0 + v_{x0} t + \frac{1}{2} a_x t^2$$

$$v_x^2 = v_{x0}^2 + 2 a_x (x - x_0)$$

* **Exam Strategy:** List your 5 variables ($\Delta x, v_0, v, a, t$), identify the 3 knowns and 1 unknown, then choose the equation missing the unused variable.

---

## 1.3 Representing Motion Graphically

* **Slope of $x$-$t$** $= v$; **Slope of $v$-$t$** $= a$.
* **Signed Area under $v$-$t$** $= \Delta x$; **Signed Area under $a$-$t$** $= \Delta v$.

![Synchronized position velocity and acceleration motion graphs](../images/unit1_motion_graphs.png)

---

## 1.4 Reference Frames & Relative Velocity

$$\vec{v}_{AC} = \vec{v}_{AB} + \vec{v}_{BC}$$

* Velocity depends on the observer's inertial reference frame; **acceleration is identical** across all constant-velocity frames.
* Add vectors tip-to-tail when switching from moving frames (boats in rivers, passengers on trains).

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "lbl-c1",
      "type": "label",
      "x": 40,
      "y": 38,
      "text": "Case 1: Walking East (+1.2 m/s) on Eastbound Walkway (+1.5 m/s)",
      "color": "#16a34a"
    },
    {
      "id": "belt-1",
      "type": "block",
      "x": 60,
      "y": 55,
      "w": 600,
      "h": 34,
      "color": "#0d9488",
      "label": "Moving Walkway: v_B/A = +1.5 m/s (east)"
    },
    {
      "id": "v1-walkway",
      "type": "vector",
      "x1": 80,
      "y1": 115,
      "x2": 290,
      "y2": 115,
      "color": "#0d9488",
      "label": "+1.5 m/s"
    },
    {
      "id": "v1-person",
      "type": "vector",
      "x1": 290,
      "y1": 115,
      "x2": 460,
      "y2": 115,
      "color": "#2563eb",
      "label": "+1.2 m/s"
    },
    {
      "id": "v1-result",
      "type": "vector",
      "x1": 80,
      "y1": 152,
      "x2": 460,
      "y2": 152,
      "color": "#16a34a",
      "label": "v_P/A = +2.7 m/s (east)"
    },
    {
      "id": "sep",
      "type": "line",
      "x1": 40,
      "y1": 178,
      "x2": 680,
      "y2": 178,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "lbl-c2",
      "type": "label",
      "x": 40,
      "y": 205,
      "text": "Case 2: Walking West (-1.2 m/s) Against Eastbound Walkway (+1.5 m/s)",
      "color": "#7c3aed"
    },
    {
      "id": "v2-walkway",
      "type": "vector",
      "x1": 80,
      "y1": 240,
      "x2": 290,
      "y2": 240,
      "color": "#0d9488",
      "label": "+1.5 m/s"
    },
    {
      "id": "v2-person",
      "type": "vector",
      "x1": 290,
      "y1": 270,
      "x2": 122,
      "y2": 270,
      "color": "#dc2626",
      "label": "-1.2 m/s"
    },
    {
      "id": "v2-result",
      "type": "vector",
      "x1": 80,
      "y1": 302,
      "x2": 122,
      "y2": 302,
      "color": "#7c3aed"
    },
    {
      "id": "v2-res-lbl",
      "type": "label",
      "x": 136,
      "y": 306,
      "text": "v_P/A = +0.3 m/s (still east relative to terminal!)",
      "color": "#7c3aed"
    }
  ]
}
```

---

## 1.5 Two-Dimensional Vectors & Projectiles

* Resolve initial velocity: $v_{0x} = v_0 \cos\theta$, $v_{0y} = v_0 \sin\theta$.
* **Independence of Axes:** Horizontal motion has $a_x = 0$ ($v_x = \text{const}$); vertical motion is pure free fall ($a_y = -g = -9.8\text{ m/s}^2$).
* **At the apex:** $v_y = 0$, while $v_x = v_{0x}$ and $a_y = -g \neq 0$!

```physics-diagram
{
  "version": 1,
  "width": 720,
  "height": 320,
  "showGrid": true,
  "elements": [
    {
      "id": "div-15",
      "type": "line",
      "x1": 340,
      "y1": 20,
      "x2": 340,
      "y2": 300,
      "dashed": true,
      "color": "#64748b"
    },
    {
      "id": "t-left",
      "type": "label",
      "x": 45,
      "y": 38,
      "text": "2D Vector Decomposition",
      "color": "#2563eb"
    },
    {
      "id": "v-hyp",
      "type": "vector",
      "x1": 70,
      "y1": 250,
      "x2": 250,
      "y2": 110,
      "color": "#2563eb"
    },
    {
      "id": "lbl-v",
      "type": "label",
      "x": 115,
      "y": 165,
      "text": "v₀",
      "color": "#2563eb"
    },
    {
      "id": "v-x",
      "type": "vector",
      "x1": 70,
      "y1": 250,
      "x2": 250,
      "y2": 250,
      "color": "#16a34a"
    },
    {
      "id": "lbl-vx",
      "type": "label",
      "x": 105,
      "y": 278,
      "text": "v_x = v₀ cosθ",
      "color": "#16a34a"
    },
    {
      "id": "v-y",
      "type": "vector",
      "x1": 250,
      "y1": 250,
      "x2": 250,
      "y2": 110,
      "color": "#dc2626",
      "label": "v_y = v₀ sinθ"
    },
    {
      "id": "lbl-theta",
      "type": "label",
      "x": 112,
      "y": 240,
      "text": "θ",
      "color": "#d97706"
    },
    {
      "id": "t-right",
      "type": "label",
      "x": 385,
      "y": 38,
      "text": "Projectile at Apex (v_y = 0)",
      "color": "#7c3aed"
    },
    {
      "id": "ground-15",
      "type": "line",
      "x1": 370,
      "y1": 265,
      "x2": 690,
      "y2": 265,
      "dashed": false,
      "color": "#64748b"
    },
    {
      "id": "arc-15",
      "type": "pen",
      "points": [[390, 265], [430, 180], [480, 125], [530, 105], [580, 125], [630, 180], [670, 265]],
      "color": "#7c3aed",
      "strokeWidth": 2.5
    },
    {
      "id": "apex-ball",
      "type": "circle",
      "cx": 530,
      "cy": 105,
      "r": 12,
      "color": "#7c3aed"
    },
    {
      "id": "apex-vx",
      "type": "vector",
      "x1": 542,
      "y1": 105,
      "x2": 640,
      "y2": 105,
      "color": "#16a34a",
      "label": "v_x (const)"
    },
    {
      "id": "apex-g",
      "type": "vector",
      "x1": 530,
      "y1": 117,
      "x2": 530,
      "y2": 195,
      "color": "#dc2626",
      "label": "a = g ↓"
    },
    {
      "id": "apex-note",
      "type": "label",
      "x": 405,
      "y": 295,
      "text": "a_x = 0, a_y = -g throughout flight",
      "color": "#64748b"
    }
  ]
}
```

---

## Interactive Lab: Projectile Launch & Trajectory

* **Try This:** Launch at $30^\circ$, $45^\circ$, and $60^\circ$ with the same speed — verify that complementary angles ($30^\circ$ & $60^\circ$) achieve the exact same horizontal range on level ground!

```physics-sim
{
  "scenario": "projectile",
  "title": "Unit 1.5 Lab: 2D Projectile Motion",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "showVectors": true
}
```

---

## Worked Example: Horizontal Cliff Launch

> A ball rolls horizontally at $v_{0x} = 8.0\text{ m/s}$ off a $45\text{ m}$ cliff ($g = 10\text{ m/s}^2$). Find time of flight and horizontal landing range.

1. **Vertical axis finds time ($v_{0y} = 0$):**
   $$\Delta y = -45 = 0 - \frac{1}{2}(10)t^2 \implies t^2 = 9 \implies t = 3.0\text{ s}$$
2. **Horizontal axis uses that same time ($a_x = 0$):**
   $$\Delta x = v_{0x} t = (8.0\text{ m/s})(3.0\text{ s}) = 24\text{ m}$$
3. **Key Insight:** Doubling $v_{0x}$ does **not** change hang time $t$ — it only doubles horizontal range!

---

## Unit 1 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Claiming acceleration is zero at the top of a projectile's flight ($a_y = -g$ the entire time!).
* Confusing **area under $v$-$t$** (displacement, signed) with total distance (sum of absolute areas).
* Applying constant-$a$ kinematics to non-constant acceleration (e.g., oscillating springs).

### Quick Check
1. A car moves at $v = -12\text{ m/s}$ with $a = -3\text{ m/s}^2$. Is it speeding up or slowing down?  
   *(Answer: **Speeding up** in the negative direction — same sign!)*
2. What does the area under an acceleration-vs-time graph give?  
   *(Answer: **Change in velocity**, $\Delta v$ — not final velocity alone!)*

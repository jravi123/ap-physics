# Unit 3: Work, Energy & Power
## AP Physics 1 — Scalar Conservation Laws & System Energy Transfers

* **3.1** Translational Kinetic Energy ($K = \frac{1}{2}mv^2$)
* **3.2** Work ($W = F_\parallel d = \int F\,dx$) & Work–Energy Theorem
* **3.3** Gravitational & Elastic Potential Energy
* **3.4** Conservation of Mechanical Energy & Bar Charts
* **3.5** Mechanical Power ($P = \Delta E/\Delta t = F_\parallel v$)

> **Big Idea:** Energy is a **scalar** bookkeeping quantity — specify your system boundary carefully so you know which interactions store internal **potential energy** versus doing external **work**.

---

## 3.1 Translational Kinetic Energy

$$K = \frac{1}{2} m v^2$$

* Kinetic energy is always **non-negative** ($K \ge 0$) and depends on **speed squared** (quadratic scaling!).
* Doubling speed **quadruples** kinetic energy — which is why car braking distance scales as $v^2$!

![Quadratic kinetic energy versus speed scaling curve](../images/unit3_kinetic_energy_scaling.png)

---

## 3.2 Work & Force–Position Graphs

$$W = F d \cos\theta = \Delta K \quad (\text{net work})$$

* Only the force component **parallel** to displacement does work; perpendicular forces (like $F_N$ on a flat floor or centripetal force in circular motion) do **zero work**.
* For a variable force (like a spring), work equals the **signed area under the $F$-$x$ graph**.

![Work calculated as signed area under force versus position graph](../images/unit3_work_force_position.png)

---

## 3.3 Gravitational & Spring Potential Energy

$$\Delta U_g = mg\Delta y \; (\text{near surface}), \qquad U_g = -\frac{G m_1 m_2}{r} \; (\text{universal}), \qquad U_s = \frac{1}{2}k(\Delta x)^2$$

* Potential energy belongs to a **system** of interacting objects (e.g., Earth + ball), never a single isolated object!
* Universal $U_g$ is negative and approaches $0$ as $r \to \infty$; escape speed occurs when $K + U_g = 0$.

![Universal gravitational potential energy well approaching zero at infinity](../images/unit3_universal_potential_energy.png)

---

## 3.4 Conservation of Mechanical Energy & LOL Charts

$$E_i + W_{\text{ext}} = E_f \quad \Longleftrightarrow \quad K_i + U_i + W_{\text{ext}} = K_f + U_f + \Delta E_{\text{th}}$$

* In a **closed, frictionless system** ($W_{\text{ext} = 0$, $\Delta E_{\text{th} = 0$), total mechanical energy $K + U$ stays constant regardless of path shape!
* With kinetic friction, mechanical energy converts to thermal energy: $\Delta E_{\text{th} = f_k d$.

![Mechanical energy LOL bar charts across positions](../images/unit3_energy_bar_charts.png)

---

## Interactive Lab: Spring–Incline Energy Conservation

* **Try This:** Adjust the incline angle and spring constant $k$, then watch kinetic energy, gravitational potential energy, and elastic potential energy exchange continuously!

```physics-sim
{
  "scenario": "incline",
  "title": "Unit 3.4 Lab: Ramp Energy Conservation & Friction",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "mass1": 3,
  "inclineDeg": 30,
  "friction": 0,
  "showVectors": true
}
```

---

## 3.5 Mechanical Power

$$P_{\text{avg}} = \frac{W}{\Delta t} = \frac{\Delta E}{\Delta t}, \qquad P_{\text{inst}} = \vec{F} \cdot \vec{v} = F v \cos\theta$$

* Power measures the **rate** of energy transfer (Watts: $1\text{ W} = 1\text{ J/s}$).
* Climbing stairs twice as fast performs the **same work** $\Delta U_g = mgh$, but requires **double the power**!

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

---

## Worked Example: Spring Launcher + Friction Patch

> A spring ($k = 400\text{ N/m}$) compressed by $x = 0.20\text{ m}$ fires a $0.50\text{ kg}$ block across a rough patch ($\mu_k = 0.25$, length $d = 2.0\text{ m}$, $g = 10\text{ m/s}^2$). Find the exit speed $v$.

1. **Initial elastic energy:**
   $$U_{s,i} = \frac{1}{2}kx^2 = \frac{1}{2}(400)(0.20)^2 = 8.0\text{ J}$$
2. **Thermal energy lost to friction:**
   $$\Delta E_{\text{th}} = f_k d = \mu_k m g d = (0.25)(0.50)(10)(2.0) = 2.5\text{ J}$$
3. **Final kinetic energy & speed:**
   $$K_f = 8.0 - 2.5 = 5.5\text{ J} \implies v = \sqrt{\frac{2(5.5)}{0.50}} = \sqrt{22} \approx 4.7\text{ m/s}$$

---

## Unit 3 Pitfalls & Quick Check

### Top AP Exam Pitfalls
* Including gravitational potential energy $U_g$ for a **block-only** system (if Earth is outside the system, gravity does external work instead!).
* Thinking the speed at the bottom of a frictionless slide depends on the **mass** ($m$ cancels in $mgh = \frac{1}{2}mv^2$!) or the **slope shape** (only vertical height $h$ matters!).
* Confusing **work** (Joules) with **power** (Joules per second).

### Quick Check
1. Two identical cars cruise at $30\text{ mph}$ and $60\text{ mph}$. How many times longer is the stopping distance at $60\text{ mph}$ under identical braking force?  
   *(Answer: **4 times longer**, since $K \propto v^2$ and $W = f_k d$!)*
2. Does the normal force do work on a block sliding down a stationary ramp?  
   *(Answer: **Zero work**, because $\vec{F}_N \perp \Delta\vec{r}$ everywhere!)*

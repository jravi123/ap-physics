# Unit 1.3: Representing Motion

<a id="1.3.A.1"></a>
## Multiple Representations of Motion

Motion can be represented with motion diagrams (strobe dots), position-time ($x$-$t$) graphs, velocity-time ($v$-$t$) graphs, acceleration-time ($a$-$t$) graphs, equations, and verbal descriptions.

<a id="1.3.A.2"></a>
## Kinematic Equations for Constant Acceleration

When acceleration $a_x$ is constant, three kinematic equations describe linear motion:

$$v_x = v_{x0} + a_x t$$

$$x = x_0 + v_{x0} t + \frac{1}{2} a_x t^2$$

$$v_x^2 = v_{x0}^2 + 2 a_x (x - x_0)$$

Near Earth's surface, free-fall acceleration is downward and constant with $g \approx 9.8\text{ m/s}^2$ (or $10\text{ m/s}^2$ on AP Physics 1 estimates).

<a id="1.3.A.4"></a>
## Reading Motion Graphs (Slopes and Areas)

```mermaid
flowchart LR
    X["Position x(t)"] -->|"Slope = Instantaneous Velocity"| V["Velocity v(t)"]
    V -->|"Slope = Instantaneous Acceleration"| A["Acceleration a(t)"]
    A -->|"Area = Change in Velocity (Delta v)"| V
    V -->|"Area = Displacement (Delta x)"| X
    classDef term fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e,stroke-width:2px
    class X,V,A term
```

*   **Slope of $x(t)$ graph** = instantaneous velocity $v$.
*   **Slope of $v(t)$ graph** = instantaneous acceleration $a$.
*   **Area under $v(t)$ curve** = displacement $\Delta x$.
*   **Area under $a(t)$ curve** = change in velocity $\Delta v$.

![Constant Acceleration Motion Graphs: x(t), v(t), and a(t) Slopes and Areas](images/unit1_motion_graphs.png)

>[!CALLOUT] Boundary Statement (Nonuniform Acceleration)
> You will not be asked to perform quantitative calculations with nonuniform acceleration on the AP Physics 1 Exam, but you MUST be able to qualitatively sketch and interpret graphs where acceleration changes over time.

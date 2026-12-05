# Unit 2: Projectile Motion & Pull-Release Trajectories

A **projectile** is any object launched into the air that moves solely under the influence of gravity (ignoring air resistance). Its beauty lies in **independence of motion**:
* **Horizontal motion** has zero acceleration ($a_x = 0$), so $v_x = v_0 \cos\theta$ stays constant.
* **Vertical motion** accelerates downward at $g$ ($a_y = -g$), so $v_y(t) = v_0 \sin\theta - gt$.

Combining both equations gives the classic parabolic trajectory:

$$y(x) = x \tan\theta - \frac{g x^2}{2 v_0^2 \cos^2\theta}$$

## Interactive Lab: Slingshot Pull & Release

Grab the projectile mass, pull it back to aim, and watch the **dashed predicted trajectory** update live before you even let go! Release to launch and inspect the equal-time **strobe dots** along the arc:
* Notice that the horizontal spacing between strobe dots never changes ($v_x$ is constant).
* Notice that the vertical spacing shrinks as the ball climbs, reaches zero at the apex ($v_y = 0$), and grows again on the way down.
* Experiment with changing **Gravity ($g$)** from Earth ($9.8\text{ m/s}^2$) down to the Moon ($1.6\text{ m/s}^2$) or up to Jupiter ($24.8\text{ m/s}^2$).

```physics-sim
{
  "scenario": "projectile",
  "title": "Projectile Motion: Pull, Aim & Release",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "showVectors": true
}
```

## Range & Maximum Height Formulas

For a projectile launched from ground level ($y_0 = 0$) at speed $v_0$ and angle $\theta$:

$$\text{Max Height } H = \frac{v_0^2 \sin^2\theta}{2g}, \qquad \text{Range } R = \frac{v_0^2 \sin(2\theta)}{g}$$

* **45 degree rule:** Maximum horizontal range on flat ground occurs when $\theta = 45^\circ$ because $\sin(90^\circ) = 1$.
* **Complementary angles:** Launching at $30^\circ$ and $60^\circ$ with the same speed $v_0$ lands at the exact same range $R$, though the $60^\circ$ arc flies higher and stays airborne longer.

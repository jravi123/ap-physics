# Unit 2.7: Kinetic and Static Friction

<a id="2.7.A.1"></a>
## Kinetic Friction

When two surfaces slide relative to each other, **kinetic friction** opposes the relative motion and does not depend on contact area:

$$|\vec{F}_{f,k}| = \mu_k |\vec{F}_N|$$

where $F_N$ is the perpendicular normal force and $\mu_k$ depends on the two surface materials.

<a id="2.7.B.1"></a>
## Static Friction

When two surfaces are **not** sliding relative to each other, **static friction** adjusts its magnitude and direction to prevent slipping, up to a maximum limit:

$$|\vec{F}_{f,s}| \le \mu_s |\vec{F}_N|, \qquad F_{f,s,\max} = \mu_s F_N$$

Typically, $\mu_s > \mu_k$ for a given pair of surfaces.

![Friction Force vs. Applied Force: Static Ramp and Kinetic Plateau](images/unit2_friction_graph.png)

>[!CALLOUT] Inclined Plane Tipping Point
> On an incline of angle $\theta$, the gravity component down the ramp is $mg\sin\theta$ and the normal force is $F_N = mg\cos\theta$. Sliding begins when $mg\sin\theta > \mu_s mg\cos\theta$, or $\tan\theta > \mu_s$.

## Interactive Lab: Inclined Plane & Friction

Vary **Incline Angle ($\theta$)** and **Friction ($\mu$)** and click **Release Block** to watch when gravity overcomes friction:

```physics-sim
{
  "scenario": "incline",
  "title": "Unit 2.7 Lab: Inclined Plane & Friction",
  "allowScenarioSwitch": false,
  "gravity": 9.8,
  "mass1": 3,
  "inclineDeg": 28,
  "friction": 0.2,
  "showVectors": true
}
```

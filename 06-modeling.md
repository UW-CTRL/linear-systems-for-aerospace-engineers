# Modeling

In the preceding chapters, we used differential equations and transfer functions to predict system responses. We now turn to an earlier step in that process: **constructing the model from the physical system**. A transfer function is useful only if the underlying equations capture the forces, motion, and assumptions relevant to the engineering question.

This chapter focuses on mechanical systems with translational and rotational motion. We will model inertia, elasticity, and damping; simplify combinations of mechanical elements; and use small-angle approximations to obtain linear equations. Two worked examples then connect the physical model to a transfer function: a coupled flywheel–mass system and a quarter-car suspension.

<!-- Adapted from AA312.Winter.2026/lectures/module_01.pdf, pages 64–79. The slides use c for damping; this chapter uses b to match the preceding chapters. Diagrams are redrawn for this book. -->

## From a physical system to an equation of motion

A mechanical model usually combines four ingredients: **inertia**, which resists acceleration; **restoring forces**, which tend to return the system toward equilibrium; **damping forces**, which dissipate energy; and **applied forces or torques**, which excite the motion. Newton's laws connect these ingredients:

```{math}
\sum F=m\ddot{x},
\qquad
\sum M_O=I_O\ddot{\theta}.
```

The first equation describes translation along a chosen axis. The second describes planar rotation about a fixed axis through $O$, with moment of inertia $I_O$ about that axis. Forces and moments must be summed with a consistent sign convention.

A useful modeling procedure is:

1. **Define the objective.** Identify the prescribed input and the quantity you want to predict. An input might be a force, a torque, or the motion of a support.
2. **Choose coordinates and reference positions.** Specify the positive direction of each displacement or angle and decide whether the coordinates are measured from an undeformed configuration or from static equilibrium.
3. **State the assumptions.** For example, specify whether a support is fixed, a connection is rigid, a beam's mass is negligible, or motion is restricted to small deflections.
4. **Draw a free-body diagram for each moving body.** Include the forces or torques acting on that body. Forces between two bodies appear with opposite directions on their respective diagrams.
5. **Relate forces to motion.** Express spring deformations, relative velocities, and geometric constraints in terms of the chosen coordinates, then apply Newton's laws.
6. **Check and use the equations.** Check units, signs, and simple limiting cases. If the equations are LTI, take the Laplace transform with zero initial state and solve for the desired output-to-input ratio.

### Measuring motion from static equilibrium

Gravity need not appear explicitly in every equation of motion. If we measure displacement from **static equilibrium**, the constant forces that balance there cancel when we write the equation for deviations from that position.

:::{admonition} Example: A vertical mass and spring
:class: example
:name: ch6-vertical-equilibrium

A mass $m$ hangs from a vertical spring with stiffness $k$. Let $q(t)$ be the spring's extension from its unstretched length, positive downward, and let $u(t)$ be an additional downward force. The equation of motion is

```{math}
m\ddot{q}=mg-kq+u(t).
```

With no additional force, the equilibrium extension is $q_{\mathrm{eq}}=mg/k$. Define the displacement from this equilibrium as $x(t)=q(t)-q_{\mathrm{eq}}$. Since $q_{\mathrm{eq}}$ is constant,

```{math}
m\ddot{x}=mg-k\left(x+\frac{mg}{k}\right)+u(t)
\quad\Longrightarrow\quad
m\ddot{x}+kx=u(t).
```

Gravity has shifted the equilibrium position, but it has not changed the stiffness of this linear spring model. It was included in the force balance and then canceled; it was not neglected.
:::

This cancellation applies to constant forces balanced at equilibrium. A force or torque that changes with the configuration can still affect the dynamics, as we will see for a pendulum.

## Restoring forces and damping

### Linear springs and rotational stiffness

For a spring attached to a fixed support, a displacement $x$ from the reference equilibrium gives the incremental restoring force

```{math}
F_{\mathrm{spring}}=-kx,
\qquad k>0.
```

The minus sign means that the force opposes the displacement. If the spring connects two moving bodies, its deformation depends on their **relative displacement**. For coordinates $x_1$ and $x_2$ measured in the same positive direction, the force on body 2 is

```{math}
F_{\mathrm{spring},2}=-k(x_2-x_1),
```

and the force on body 1 is equal and opposite. A spring does not resist a common translation of both ends: if $x_1=x_2$, its deformation does not change.

```{figure} figs/modeling-spring-two-masses.svg
:name: fig-ch6-spring-two-masses
:alt: Two masses m1 and m2 are connected by one spring k. Both displacements are measured to the right from separate equilibrium reference positions. For the illustrated case x2 greater than x1, the spring pulls mass 1 rightward and mass 2 leftward with equal magnitudes k times x2 minus x1.
:width: 100%
:align: center

A spring connecting two moving masses responds to the relative displacement $x_2-x_1$. Both coordinates are measured from equilibrium in the same positive direction. In the illustrated case, $x_2>x_1$, so the incremental forces pull the masses toward each other: $F_1=k(x_2-x_1)$ and $F_2=-k(x_2-x_1)$.
```

A **torsional spring** provides a restoring torque rather than a force:

```{math}
M_{\mathrm{spring}}=-k_\theta\theta.
```

{numref}`fig-ch6-linear-torsional-springs` compares the two spring models. In each case, a positive displacement produces a restoring action in the negative direction.

```{figure} figs/modeling-linear-torsional-springs.svg
:name: fig-ch6-linear-torsional-springs
:alt: A linear spring connects a fixed wall to a body displaced to the right from equilibrium, with its restoring force pointing left. A torsional spring connects a fixed support to a rotating body; positive angle is counterclockwise, while the restoring torque is clockwise. Dashed references mark zero displacement and zero angle.
:width: 100%
:align: center

Linear and torsional springs. Left: a positive extension $x$ gives $F_{\mathrm{spring}}=-kx$. Right: a positive counterclockwise angle $\theta$ gives the clockwise restoring torque $M_{\mathrm{spring}}=-k_\theta\theta$. The spring force or torque reverses direction when the displacement or angle changes sign.
```

Translational stiffness $k$ has units of N/m, while torsional stiffness $k_\theta$ has units of N·m/rad. A translational spring can also generate a restoring torque through a lever arm. If its extension is approximately $R\theta$ and its force acts tangentially at radius $R$, its restoring torque is approximately $-kR^2\theta$. One factor of $R$ comes from the extension and the other from the moment arm.

```{figure} figs/modeling-spring-rotating-arm.svg
:name: fig-ch6-spring-rotating-arm
:alt: A rigid arm of length R pivots at one end and connects to a translational spring at its tip, with the other spring end anchored below. The spring is unstretched when the arm is horizontal. A small counterclockwise rotation raises the tip and extends the spring by approximately R theta. The first-order moment diagram shows a downward restoring force with moment arm R, giving a clockwise torque approximately minus k R squared theta.
:width: 100%
:align: center

A translational spring acting through a rotational arm. The spring is unstretched in the horizontal reference configuration. For a small positive rotation, the extension is $x\approx R\theta$. To first order, the spring force is vertical and its moment arm is $R$, giving $M_{\mathrm{spring}}\approx-kR^2\theta$ and an equivalent angular stiffness $k_{\theta,\mathrm{eq}}=kR^2$. Only the spring's contribution to the moment balance is shown.
```

### Viscous damping

An ideal **viscous damper** produces a force proportional to relative velocity. For a damper connected to a fixed support,

```{math}
F_{\mathrm{damper}}=-b\dot{x},
\qquad b\geq0.
```

For a damper between two moving bodies, the force on body 2 is

```{math}
F_{\mathrm{damper},2}=-b(\dot{x}_2-\dot{x}_1).
```

The force on body 1 is equal and opposite, as illustrated in {numref}`fig-ch6-viscous-damping`.

```{figure} figs/modeling-viscous-damping.svg
:name: fig-ch6-viscous-damping
:alt: "Top: a damper connects a fixed support to a mass moving right, and the damping force points left. Bottom: two masses move right with mass 2 moving faster; their connecting damper pulls mass 1 rightward and mass 2 leftward. Mathematical labels show equal-and-opposite forces proportional to the relative velocity, which vanish when the velocities are equal."
:width: 100%
:align: center

Viscous damping depends on relative velocity. With one end fixed, $F_{\mathrm{damper}}=-b\dot{x}$. Between moving masses, the equal-and-opposite forces are $F_1=b(\dot{x}_2-\dot{x}_1)$ and $F_2=-b(\dot{x}_2-\dot{x}_1)$. The arrows show the case $\dot{x}_2>\dot{x}_1>0$: the damper opposes their increasing separation, even though both masses move right. Equal velocities give zero damper force, regardless of relative displacement.
```

Here, $b$ has units of N·s/m. A rotational viscous damper similarly gives $M_{\mathrm{damper}}=-b_\theta\dot{\theta}$, where $b_\theta$ has units of N·m·s/rad. Unlike a spring, a viscous damper produces no force when its ends have the same velocity, even if their relative displacement is nonzero.

For a damper with one end fixed, its instantaneous power delivered to the moving body is $F_{\mathrm{damper}}\dot{x}=-b\dot{x}^2\leq0$: it removes mechanical energy. Linear viscous damping is an approximation, however. Dry friction and high-speed aerodynamic drag generally require different force laws and can lead to nonlinear models.

Combining a fixed spring and damper with a translating mass gives the familiar model

```{math}
m\ddot{x}+b\dot{x}+kx=u(t).
```

The same force laws will appear in larger systems, but the displacement and velocity entering each element must be measured between its two ends.

## Equivalent stiffness and simplified mechanical models

### An elastic structure can act like a spring

Not every restoring force comes from a coil spring. A beam, rod, cable, or other elastic structure can sometimes be replaced by an **equivalent spring** at the location where it connects to the rest of the system. If a small static force $F$ causes a displacement $x$ at that location, the equivalent stiffness is $k_{\mathrm{eq}}=F/x$.

```{figure} figs/modeling-equivalent-beam.svg
:name: fig-ch6-equivalent-beam
:alt: A cantilever beam with a tip mass bends under a downward force. An equivalent vertical spring and mass represent the same tip displacement and static stiffness, with k equivalent equal to 3 E I b divided by L cubed.
:width: 100%
:align: center

A flexible beam can supply the restoring force in a lumped mass–spring model. For the tip-loaded cantilever shown, $k_{\mathrm{eq}}=3EI_b/L^3$, assuming small deflections and negligible beam inertia relative to the attached mass.
```

The table below gives several useful static stiffnesses for uniform, linearly elastic members. The corresponding supports, loads, and measured displacements are shown in {numref}`fig-ch6-elastic-members`, in the same order. Here, $E$ is Young's modulus, $A$ is cross-sectional area, $L$ is length, and $I_b$ is the **second moment of area** of the beam's cross section. The subscript distinguishes $I_b$, with units of m$^4$, from a body's mass moment of inertia, with units of kg·m$^2$.

| Member and loading | Displacement used in $F/x$ | Equivalent stiffness |
| :--- | :--- | :--- |
| Axially loaded bar, one end fixed | Axial displacement of the loaded end | $EA/L$ |
| Cantilever beam, transverse force at its free end | Transverse tip deflection | $3EI_b/L^3$ |
| Simply supported beam, transverse force at midspan | Midspan deflection | $48EI_b/L^3$ |
| Beam fixed at both ends, transverse force at midspan | Midspan deflection | $192EI_b/L^3$ |
| Beam fixed at one end and guided at the other, transverse end force | Guided-end displacement, with end rotation prevented | $12EI_b/L^3$ |

```{figure} figs/modeling-elastic-member-stiffnesses.svg
:name: fig-ch6-elastic-members
:alt: "Five diagrams matching the stiffness table: an axially loaded bar fixed at one end; a cantilever with a transverse tip force; a simply supported beam with a midspan force; a beam fixed at both ends with a midspan force; and a fixed-guided beam with a transverse end force. Blue arrows mark applied forces, orange arrows mark displacements, and dashed gray lines show undeformed positions. The guided end moves vertically without rotating."
:width: 100%
:align: center

Member and loading configurations for the equivalent stiffnesses in the table. In each case, $x$ is the displacement at the point where $F$ is applied, measured in the force direction, and $L$ is the undeformed member length. The beam deflections are exaggerated. Pins and rollers allow rotation, fixed supports prevent rotation and translation, and the guided end in (e) permits vertical translation while preventing rotation.
```

The bending formulas use small-deflection Euler–Bernoulli beam theory. Their different numerical factors reflect the different supports and loading locations: the same material and cross section do not imply the same stiffness.

The beam's mass does not appear in $k_{\mathrm{eq}}=F/x$ because this stiffness comes from a **static** force–deflection calculation: there is no acceleration and therefore no inertial force. Replacing the beam by a **massless spring** in a dynamic model makes an additional assumption. For a beam carrying a tip mass $m$, we assume that **the beam's mass is much smaller than the attached mass**, $m_{\mathrm{beam}}\ll m$, so the beam's contribution to inertia can be neglected. The beam supplies the restoring force, while the attached mass supplies essentially all the inertia.

```{margin} Learning more about effective mass
The theory used to calculate a beam's effective mass is typically covered in a more advanced course on structural dynamics or mechanical vibrations. Its derivation is beyond the scope of these course notes.
```

This approximation also requires frequencies low enough that the beam's deformation remains close to its static bending shape. If the beam's mass is not negligible compared with the attached mass, we must account for its inertia, for example by including an effective beam mass in the equation of motion. If several bending modes contribute significantly, a model that represents the beam's distributed mass and deformation is needed. The static stiffness remains useful, but it alone does not describe the beam's dynamic response.

### Springs in parallel and series

Spring combinations are determined by **motion and force compatibility**, not simply by how the drawing looks.

For springs in **parallel**, both ends share the same relative displacement $x$. Their forces add:

```{math}
F=k_1x+k_2x=(k_1+k_2)x,
\qquad k_{\mathrm{eq}}=k_1+k_2.
```

For springs in **series**, a massless intermediate junction transmits the same force $F$ through both springs, while their extensions add:

```{math}
x=\frac{F}{k_1}+\frac{F}{k_2},
\qquad
\frac{1}{k_{\mathrm{eq}}}=\frac{1}{k_1}+\frac{1}{k_2}.
```

Thus, $k_{\mathrm{eq}}=k_1k_2/(k_1+k_2)$. The massless-junction assumption matters: a moving mass between the springs needs its own force balance and cannot generally be eliminated by this static combination.

```{figure} figs/modeling-spring-networks.svg
:name: fig-ch6-spring-networks
:alt: Parallel, series, and mixed spring networks connect a fixed support to an applied force through massless junctions. The mixed network has springs k1 and k3 in parallel, followed by spring k2 in series.
:width: 100%
:align: center

Equivalent spring networks. Parallel elements share a displacement; series elements transmit the same force through a massless junction. The bars in the diagram are rigid and massless.
```

Networks containing only ideal viscous dampers have analogous rules: parallel damping coefficients add, and series coefficients combine through their reciprocals. An arbitrary mixed spring–damper network, however, must be analyzed using its actual relative motions and force balances.

:::{admonition} Example: A beam and spring supporting a mass
:class: example
:name: ch6-beam-spring-series

A cantilever beam supplies an equivalent stiffness $k_1=3EI_b/L^3$. Its tip connects through a spring $k_2$ to a mass $m$. Neglect the beam's inertia and measure the mass displacement from static equilibrium.

```{figure} figs/modeling-beam-spring-mass.svg
:name: fig-ch6-beam-spring-mass
:alt: A cantilever supports a mass m through spring k2 at its tip. Beside it, an equivalent network replaces the beam with spring k1 in series with k2. Downward displacements xb and x describe the beam tip and mass, so spring k2 extends by x minus xb. An optional dashed green spring k3 connects the beam tip to a fixed support, in parallel with k1. An applied force u acts downward on the mass.
:width: 100%
:align: center

A beam and spring supporting a mass, and the equivalent spring network. The beam-tip displacement $x_b$ and mass displacement $x$ are measured downward from static equilibrium; the incremental extension of $k_2$ is $x-x_b$. First consider the system without the dashed green spring $k_3$, which is added in the second part of the example. Beam deflections and displacements are exaggerated.
```

As shown in {numref}`fig-ch6-beam-spring-mass`, the mass's displacement is the sum of the beam-tip deflection and the extension of $k_2$. The same incremental force passes through both (and that their displacement is not necessarily equal), so they act in series:

```{math}
k_{\mathrm{eq}}=\left(\frac{1}{k_1}+\frac{1}{k_2}\right)^{-1},
\qquad
m\ddot{x}+k_{\mathrm{eq}}x=u(t).
```

Comparing the standard second order system format, we can see that the undamped natural frequency is $\omega_n=\sqrt{k_{\mathrm{eq}}/m}$.

If an additional spring $k_3$ connects the beam tip directly to a fixed support, it acts in parallel with $k_1$ since both the $k_3$ spring and beam experience the same displacement. This pair is then in series with $k_2$, giving

```{math}
k_{\mathrm{eq}}=
\left(\frac{1}{k_1+k_3}+\frac{1}{k_2}\right)^{-1}.
```

For example, if all three stiffnesses equal $k_0$, then $k_{\mathrm{eq}}=2k_0/3$.
:::

:::{admonition} Example: Two beams and three springs supporting a mass
:class: example
:name: ch6-two-beams-three-springs

Consider the arrangement in {numref}`fig-ch6-two-beams-springs-mass`. A spring $k_1$ connects the ceiling to the tip of a first cantilever beam. A spring $k_2$ connects that tip to the tip of a second cantilever beam below it, and a spring $k_3$ connects the second beam tip to a mass $m$. Both beams are clamped to a fixed wall at their other ends.

Neglect the inertia of both beams and all springs, and measure the downward displacements $x_1$, $x_2$, and $x$ from static equilibrium. Replace each beam by its tip stiffness,

```{math}
k_{b,1}=\frac{3E_1I_{b,1}}{L_1^3},
\qquad
k_{b,2}=\frac{3E_2I_{b,2}}{L_2^3}.
```

```{figure} figs/modeling-two-beams-springs-mass.svg
:name: fig-ch6-two-beams-springs-mass
:alt: "Three vertical springs connect the ceiling to the first cantilever tip, the first tip to the second cantilever tip, and the second tip to a mass. Both beams are clamped to a wall at their left ends. The equivalent network replaces each beam by a spring connecting its tip junction to fixed ground: kb1 acts at the upper junction and kb2 at the lower junction. Downward displacements are x1, x2, and x for the two beam tips and mass, and the applied force u acts downward on the mass."
:width: 100%
:align: center

Two cantilever beams supporting a mass through three springs. Each beam supplies a separate restoring force to its tip because its opposite end is fixed. In the equivalent network, $k_{b,1}$ and $k_{b,2}$ therefore connect their respective junctions to ground. The extensions of the three physical springs are $x_1$, $x_2-x_1$, and $x-x_2$. Displacements from static equilibrium are exaggerated.
```

Start at the upper junction. The ceiling spring $k_1$ and the first beam stiffness $k_{b,1}$ both experience the displacement $x_1$, so they act in parallel:

```{math}
K_1=k_1+k_{b,1}.
```

From the second junction, the path through $k_2$ and $K_1$ is a series combination. The second beam provides another path to ground, so $k_{b,2}$ acts in parallel with that combination:

```{math}
K_2=k_{b,2}+\left(\frac{1}{k_2}+\frac{1}{K_1}\right)^{-1}
=k_{b,2}+\frac{k_2K_1}{k_2+K_1}.
```

Finally, $k_3$ acts in series with $K_2$. The stiffness seen by the mass is therefore

```{math}
k_{\mathrm{eq}}=\left(\frac{1}{k_3}+\frac{1}{K_2}\right)^{-1},
\qquad
m\ddot{x}+k_{\mathrm{eq}}x=u(t).
```

Although the three physical springs are drawn one below another, their forces are not generally equal: each beam carries part of the load into the wall. This is why we must include the beam stiffnesses before applying the series rule. The reductions above rely on the beam-tip junctions having negligible inertia.

For example, if all five stiffnesses equal $k_0$, then $K_1=2k_0$, $K_2=5k_0/3$, and $k_{\mathrm{eq}}=5k_0/8$.
:::

## Small-angle approximations and linearization

Physical force laws can depend nonlinearly on the coordinates. We can often obtain a useful linear model by describing **small deviations from an equilibrium** and retaining only first-order terms.

Consider a pendulum with a fixed pivot, moment of inertia $I$ about the pivot, and mass $m$ whose center of mass is a distance $\ell$ from the pivot. A torsional spring and, optionally, a rotational viscous damper act at the pivot. Let $\theta$ be measured from the hanging equilibrium and let the applied torque $\tau(t)$ be positive in the direction of increasing $\theta$.

```{figure} figs/modeling-pendulum.svg
:name: fig-ch6-pendulum
:alt: A pendulum swings about a fixed pivot with a torsional spring. Angle theta is measured counterclockwise from downward vertical. Applied torque tau is positive counterclockwise, and gravity acts downward at the mass.
:width: 100%
:align: center

The gravitational moment depends on the pendulum angle. A rotational damper, if present, adds the torque $-b_\theta\dot{\theta}$ to the model shown.
```

Gravity acts with a perpendicular moment arm $\ell\sin\theta$, so the rotational equation is

```{math}
I\ddot{\theta}+b_\theta\dot{\theta}
+k_\theta\theta+mg\ell\sin\theta=\tau(t).
```

The term $\sin\theta$ makes this equation nonlinear. For small angles **measured in radians**, the Taylor expansions give

```{math}
\sin\theta=\theta-\frac{\theta^3}{6}+\cdots\approx\theta,
\qquad
\cos\theta=1-\frac{\theta^2}{2}+\cdots\approx1.
```

Retaining the first-order terms in the equation of motion yields

```{math}
:label: eq-ch6-linear-pendulum
I\ddot{\theta}+b_\theta\dot{\theta}
+(k_\theta+mg\ell)\theta=\tau(t).
```

Unlike the constant gravity force in the vertical spring example, the gravitational torque changes with the configuration. Its linear contribution $mg\ell\theta$ therefore remains and supplies an additional restoring stiffness about the hanging equilibrium.

With constant parameters, the approximate dynamics are LTI. Their natural frequency and damping ratio are

```{math}
\omega_n=\sqrt{\frac{k_\theta+mg\ell}{I}},
\qquad
\zeta=\frac{b_\theta}{2\sqrt{I(k_\theta+mg\ell)}}.
```

For a point mass on a massless rod, $I=m\ell^2$. With no spring or damping, this reduces to the familiar small-angle frequency $\omega_n=\sqrt{g/\ell}$. The torque-to-angle transfer function, from zero initial state, is

```{math}
\frac{\Theta(s)}{\mathcal{T}(s)}
=\frac{1}{Is^2+b_\theta s+k_\theta+mg\ell},
```

where $\mathcal{T}(s)=\mathcal{L}\{\tau(t)\}(s)$.

Linearization is a **local approximation**, not a change in the underlying physics. Its accuracy depends on the size of the angular excursion and the task. For example, at $\theta=0.1$ rad, replacing $\sin\theta$ by $\theta$ has a relative error of about $0.17\%$. A different equilibrium can give a different linearized stiffness, and large-angle motion requires the nonlinear equation.

## Worked example: A coupled flywheel–mass system

A flywheel of radius $R$ rotates about a fixed axis with moment of inertia $I$. A massless cable wraps around the rim without slipping. Each cable end connects to a spring of stiffness $k$: the left spring connects to ground, and the right spring connects to a translating mass $m$. An additional force $u(t)$ acts downward on the mass.

Let $x(t)$ be the mass's downward displacement and $\theta(t)$ the flywheel's counterclockwise rotation, both measured from static equilibrium. We neglect bearing friction and damping, and assume the cable stays taut. Static gravity and preload forces are already balanced at the reference equilibrium; the forces below are increments from that balance.

```{figure} figs/modeling-flywheel-mass.svg
:name: fig-ch6-flywheel-mass
:alt: A no-slip cable wraps around a fixed-axis flywheel of radius R and inertia I. Its left end connects through spring k to ground; its right end connects through spring k to mass m. Positive theta is counterclockwise and positive x is downward. Incremental force diagrams show upward force k R theta at the left rim, downward force k times x plus R theta at the right rim, and the corresponding upward spring force on the mass.
:width: 100%
:align: center

A coupled rotational–translational model and its incremental force diagrams. Pivot reactions are omitted from the flywheel diagram because their moment about the pivot is zero. Gravity and preload cancel when the static equilibrium balance is subtracted.
```

### Relate the spring deformations to the coordinates

The no-slip condition gives cable travel $R\theta$. Positive counterclockwise rotation moves the left cable end downward and the right cable end upward. The left spring therefore shortens by $R\theta$, while the right spring's extension increases by $x+R\theta$.

The incremental force on the left rim is $kR\theta$ upward. On the right rim, it is $k(x+R\theta)$ downward. Both produce clockwise restoring moments for positive $x$ and $\theta$. On the mass, the right spring supplies the opposite force, upward.

### Apply the rotational and translational balances

Taking counterclockwise moments about the flywheel pivot gives

```{math}
I\ddot{\theta}=-R(kR\theta)-R\bigl(k(x+R\theta)\bigr).
```

The mass's downward force balance is $m\ddot{x}=u-k(x+R\theta)$. Rearranging gives the coupled equations

```{math}
:label: eq-ch6-flywheel-eom
\begin{aligned}
I\ddot{\theta}+2kR^2\theta+kRx&=0,\\
m\ddot{x}+kx+kR\theta&=u(t).
\end{aligned}
```

The right spring's deformation involves both coordinates, so the equations are coupled. The no-slip condition relates cable motion to rotation, but the elastic spring between the cable and mass still allows $x$ and $\theta$ to vary independently.

### Obtain the force-to-displacement transfer function

Set the initial displacement, angle, and their velocities to zero, then take Laplace transforms:

```{math}
\begin{aligned}
(Is^2+2kR^2)\Theta(s)+kRX(s)&=0,\\
(ms^2+k)X(s)+kR\Theta(s)&=U(s).
\end{aligned}
```

Eliminating $\Theta(s)$ gives

```{math}
:label: eq-ch6-flywheel-transfer
\frac{X(s)}{U(s)}
=\frac{Is^2+2kR^2}
{(ms^2+k)(Is^2+2kR^2)-k^2R^2}.
```

There are two useful checks. The denominator is fourth order, consistent with two independent coordinates, each governed by a second-order equation. At $s=0$, the static compliance is $G(0)=2/k$: the two equal springs act in series when the flywheel is free to rotate. Because this model has no damping, that static compliance is not a guarantee that a step response settles to a final value.

## Worked example: A quarter-car suspension

A quarter-car model represents one wheel and the portion of the chassis it supports. The **sprung mass** $m$ represents the chassis, while the **unsprung mass** $m_w$ represents the wheel and associated moving hardware. A suspension spring $k$ and damper $b$ connect the two masses in parallel. The tire supplies an additional vertical stiffness $k_w$ between the wheel and the road.

Let $y(t)$ be chassis displacement, $z(t)$ wheel displacement, and $u(t)$ prescribed road displacement, all positive upward. The mass coordinates are measured from the static equilibrium over a level road, and $u=0$ is the reference road height. We assume small vertical motion, linear elements, negligible tire damping, and continuous tire contact with the road.

Our output is the chassis motion, so the desired transfer function is $G(s)=Y(s)/U(s)$. Here the input is a **displacement**, rather than an applied force.

```{figure} figs/modeling-quarter-car.svg
:name: fig-ch6-quarter-car
:alt: A chassis mass m with upward displacement y is connected to wheel mass m w, with upward displacement z, by spring k and damper b in parallel. Tire stiffness k w connects the wheel to prescribed road displacement u. Incremental force diagrams show suspension force F s upward on the chassis and downward on the wheel, and tire force F t upward on the wheel.
:width: 100%
:align: center

A two-mass quarter-car model. The force arrows indicate the positive directions for the signed incremental forces $F_s$ and $F_t$; negative values reverse those directions. Weight and static support forces cancel at equilibrium.
```

### Write the forces using relative motion

The upward suspension force on the chassis is

```{math}
F_s=k(z-y)+b(\dot{z}-\dot{y}).
```

The force on the wheel from the same connection is $-F_s$. The tire supplies the upward incremental force $F_t=k_w(u-z)$. Thus, a rising wheel relative to the chassis pushes the chassis upward, while a rising road relative to the wheel pushes the wheel upward.

Applying Newton's second law to each mass gives

```{math}
\begin{aligned}
m\ddot{y}&=k(z-y)+b(\dot{z}-\dot{y}),\\
m_w\ddot{z}&=k(y-z)+b(\dot{y}-\dot{z})+k_w(u-z).
\end{aligned}
```

Collecting the terms associated with each coordinate,

```{math}
:label: eq-ch6-quarter-car-eom
\begin{aligned}
m\ddot{y}+b\dot{y}+ky&=b\dot{z}+kz,\\
m_w\ddot{z}+b\dot{z}+(k+k_w)z&=b\dot{y}+ky+k_wu.
\end{aligned}
```

The suspension forces are equal and opposite on the two masses. Checking this pair is a useful way to catch a sign error before performing any algebra.

### Eliminate the wheel displacement in the Laplace domain

From zero initial state, the transformed equations are

```{math}
\begin{aligned}
(ms^2+bs+k)Y(s)&=(bs+k)Z(s),\\
(m_ws^2+bs+k+k_w)Z(s)&=(bs+k)Y(s)+k_wU(s).
\end{aligned}
```

For readability, define $A(s)=ms^2+bs+k$ and $B(s)=m_ws^2+bs+k+k_w$. Multiply the first equation by $B(s)$ and use the second to eliminate $Z(s)$:

```{math}
A(s)B(s)Y(s)=(bs+k)^2Y(s)+k_w(bs+k)U(s).
```

The road-to-chassis transfer function is therefore

```{math}
:label: eq-ch6-quarter-car-transfer
G(s)=\frac{Y(s)}{U(s)}
=\frac{k_w(bs+k)}
{(ms^2+bs+k)(m_ws^2+bs+k+k_w)-(bs+k)^2}.
```

Expanding the denominator gives an equivalent form,

```{math}
G(s)=\frac{k_w(bs+k)}{\Delta(s)},
```

where

```{math}
\begin{aligned}
\Delta(s)={}&mm_ws^4+b(m+m_w)s^3\\
&+\bigl[m(k+k_w)+m_wk\bigr]s^2+bk_ws+kk_w.
\end{aligned}
```

### Interpret and check the model

The fourth-order denominator reflects the two moving masses. The transfer function is dimensionless because it relates one displacement to another. At $s=0$,

```{math}
G(0)=\frac{k_wk}{kk_w}=1.
```

For positive masses and stiffnesses with $b>0$, the model's natural motions decay. If the road rises to a new constant height and remains there, the chassis eventually rises by the same amount. During the transient, however, the chassis and wheel can move differently, creating the suspension motion that the spring and damper act on.

This model predicts vertical motion under the assumptions stated above. It does not describe tire lift-off, suspension travel stops, nonlinear damping, or pitch and roll of the full vehicle. Changing the output—for example, to suspension travel $y-z$—would give a different transfer function from the same equations of motion.

### Explore the step response in MATLAB

How do the suspension stiffness $k$ and damping coefficient $b$ change the chassis response to a sudden rise in road height? We can use MATLAB to evaluate the transfer function derived above and compare responses while changing one coefficient at a time. The following code is adapted from the course's car-suspension script and requires Control System Toolbox. The {download}`complete MATLAB script <code/car_suspension.m>` also includes the formatting and export commands used to generate the figures below.

Use a sprung mass of $m=280$ kg, an unsprung mass of $m_w=32$ kg, and a tire stiffness of $k_w=175000$ N/m. The input is an idealized road step from zero to $0.1$ m at $t=0$, with the car initially at rest at its reference equilibrium. In MATLAB, `G(k,b)` constructs the road-to-chassis transfer function for the chosen coefficients:

```{literalinclude} code/car_suspension.m
:language: matlab
:start-after: "% [model]"
:end-before: "% [/model]"
```

MATLAB's [`step`](https://www.mathworks.com/help/control/ref/dynamicsystem.step.html) function computes the response to a unit step from zero initial state. By linearity, `step(roadHeight*G(k,b), t)` gives the chassis displacement for a road step of height `roadHeight`. The plotted output is $y(t)$ in meters, rather than a normalized response.

#### Change the damping coefficient

First, hold $k=15000$ N/m fixed and compare $b=500$, $1000$, and $5000$ N·s/m:

```{literalinclude} code/car_suspension.m
:language: matlab
:start-after: "% [damping]"
:end-before: "% [/damping]"
```

```{figure} figs/quarter-car-step-damping.svg
:name: fig-ch6-quarter-car-step-damping
:alt: Chassis displacement versus time for a 0.1 meter road step, with suspension stiffness fixed at 15000 newtons per meter. Damping coefficients of 500, 1000, and 5000 newton seconds per meter produce progressively smaller peak displacements and less persistent oscillation. A horizontal reference line marks the common final displacement of 0.1 meter.
:width: 100%
:align: center

Effect of damping at fixed suspension stiffness. The masses, tire stiffness, road input, and time scale are identical for all three curves. The horizontal dotted line marks the final chassis displacement, $y(\infty)=0.1$ m.
```

In {numref}`fig-ch6-quarter-car-step-damping`, the smallest damping coefficient produces the largest overshoot and the most persistent oscillation. For these parameter choices, increasing $b$ reduces both: the peak chassis displacement decreases from approximately $0.174$ m at $b=500$ N·s/m to $0.121$ m at $b=5000$ N·s/m. The final displacement is unchanged because $G(0)=1$ for every case. The suspension damper acts on the relative velocity of the two masses, so its influence must be assessed using the full two-mass model.

#### Change the suspension stiffness

Next, hold $b=500$ N·s/m fixed and compare $k=10000$ and $15000$ N/m. The tire stiffness $k_w$ remains unchanged:

```{literalinclude} code/car_suspension.m
:language: matlab
:start-after: "% [stiffness]"
:end-before: "% [/stiffness]"
```

```{figure} figs/quarter-car-step-stiffness.svg
:name: fig-ch6-quarter-car-step-stiffness
:alt: Chassis displacement versus time for a 0.1 meter road step, with damping fixed at 500 newton seconds per meter. Suspension stiffnesses of 10000 and 15000 newtons per meter give different oscillation periods and peak displacements. The stiffer suspension reaches its first peak earlier and has a slightly larger overshoot. Both responses approach 0.1 meter.
:width: 100%
:align: center

Effect of suspension stiffness at fixed damping. Changing $k$ changes the transient response while preserving the final chassis displacement. Both plots use the same axis limits to make the comparisons consistent.
```

The stiffer suspension in {numref}`fig-ch6-quarter-car-step-stiffness` responds on a shorter oscillation time scale: its first peak occurs at approximately $0.416$ s, compared with $0.495$ s for the softer suspension. Its peak displacement is also slightly larger, approximately $0.174$ m rather than $0.168$ m. Thus, changing stiffness affects both the timing and amplitude of the transient. A faster response alone does not establish a better suspension; the choice also depends on quantities such as chassis acceleration and suspension travel, which require examining additional outputs.

## Knowledge check

```{exercise} Knowledge check
:label: ch6-knowledge-check

1. What should you specify before writing an equation of motion? Why is a free-body diagram needed for each moving body?
2. Why does gravity disappear from the equation for a vertical linear spring–mass system when displacement is measured from static equilibrium? Has gravity been neglected?
3. A damper connects two bodies moving with the same velocity. Does it exert an incremental force? What if their positions are different?
4. What distinguishes springs in series from springs in parallel? Why does an intermediate mass prevent a simple series-stiffness reduction?
5. When can a flexible beam be replaced by a massless equivalent spring? What is the difference between $I_b$ in beam stiffness and $I$ in rotational dynamics?
6. What assumption gives $\sin\theta\approx\theta$, and why must the angle be expressed in radians? Does the resulting LTI model describe arbitrary pendulum motion?
7. In the flywheel example, why does the spring torque contain $R^2$? Why are both $x$ and $\theta$ needed despite the no-slip condition?
8. In the quarter-car model, what are the input and output? Why is $Y(s)/U(s)$ dimensionless, and what does its static gain of one mean?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **Specify the input, output, coordinates, positive directions, reference configuration, and assumptions.** Each body's free-body diagram identifies the forces used in its own Newton's-law equation and makes interaction-force pairs explicit.

2. **The constant weight is balanced by the spring preload at equilibrium.** Subtracting that balance removes both constant terms. Gravity was included; it shifts the reference position.

3. **An ideal viscous damper exerts no force when its ends have the same velocity.** Its force depends on relative velocity, not relative position. A spring between the bodies could still be deformed.

4. **Parallel springs share a relative displacement; series springs transmit the same force through a massless junction.** An intermediate mass can accelerate, so the spring forces need not be equal and the mass requires its own equation.

5. **When linear static stiffness captures the relevant deformation and the beam's inertia can be neglected.** The area moment $I_b$ has units of m$^4$; the mass moment of inertia $I$ has units of kg·m$^2$.

6. **Small angular deviations about the chosen equilibrium.** The Taylor expansion has leading term $\theta$ when the angle is in radians. The linear model is local and generally does not describe large-angle motion accurately.

7. **One factor of $R$ converts rotation into spring deformation; the other converts force into moment.** No slip fixes cable travel at the rim, but the spring between cable and mass can deform, leaving two independent coordinates.

8. **The input is road height and the output is chassis displacement.** Both transforms have the same units, so their ratio is dimensionless. With damping and a constant final road height, a static gain of one means the chassis ultimately changes height by the same amount.
:::

## Problems

:::{problem} A moving support as the input
:label: ch6-problem-moving-support

A mass $m$ moves horizontally and is connected to a moving support by a spring $k$ and viscous damper $b$ in parallel. Let $x(t)$ be mass displacement and $u(t)$ prescribed support displacement, measured in the same positive direction from equilibrium. No other horizontal force acts on the mass.

1. Draw the mass's free-body diagram and write its equation of motion using relative displacement and velocity.
2. From zero initial state, find $X(s)/U(s)$.
3. Find the static gain and explain its physical meaning when $b>0$.
4. Compare this transfer function with the force-to-displacement transfer function $1/(ms^2+bs+k)$. Explain why specifying the input is part of defining the model.
:::

:::{problem} A beam and spring in series
:label: ch6-problem-beam-spring

A uniform cantilever has flexural rigidity $EI_b=20$ N·m$^2$ and length $L=0.5$ m. Its tip connects through a vertical spring of stiffness $800$ N/m to a mass of $2$ kg. Neglect beam inertia and damping, and measure displacement from static equilibrium.

1. Calculate the beam's equivalent tip stiffness.
2. Find the combined stiffness experienced by the mass and its undamped natural frequency.
3. Write the force-to-displacement transfer function for an additional force applied to the mass.
4. Explain how the result changes if the beam becomes much stiffer than the connecting spring.
:::

:::{problem} A spring acting through a moment arm
:label: ch6-problem-moment-arm

A point mass $m$ lies at the end of a massless pendulum rod of length $\ell$. A linear spring of stiffness $k$ acts tangentially at radius $R$ from the pivot. For small rotation $\theta$ from the hanging equilibrium, assume the spring's incremental extension is $R\theta$ and its torque opposes $\theta$. An applied torque $\tau(t)$ acts at the pivot; neglect damping.

1. Derive the small-angle equation of motion, including gravity.
2. Identify the equivalent angular stiffness and natural frequency.
3. Find $\Theta(s)/\mathcal{T}(s)$ from zero initial state.
4. Explain why replacing the spring torque by $-kR\theta$ would be incorrect. Check the units of your torque expression.
:::

:::{problem} Unequal springs in the flywheel model
:label: ch6-problem-unequal-flywheel-springs

In the flywheel–mass example, replace the left spring by $k_L$ and the right spring by $k_R$, with both stiffnesses positive. Keep the same coordinates, assumptions, and applied force.

1. Express each spring deformation in terms of $x$ and $\theta$.
2. Derive the two equations of motion and find $X(s)/U(s)$.
3. Verify that setting $k_L=k_R=k$ recovers {eq}`eq-ch6-flywheel-transfer`.
4. For a constant applied force $u_0$, determine the equilibrium displacement $x_{\mathrm{eq}}$ and hence the **static compliance**, $x_{\mathrm{eq}}/u_0=G(0)$. Explain how this agrees with treating the two springs as a series combination. If the force is applied suddenly from rest, will the mass settle at $x_{\mathrm{eq}}$? Explain your answer using the absence of damping.
:::

:::{problem} A limiting case of the quarter-car model
:label: ch6-problem-rigid-tire

Consider the quarter-car transfer function in {eq}`eq-ch6-quarter-car-transfer`, with positive masses, stiffnesses, and damping.

1. Verify the units of each term in the chassis and wheel equations of motion.
2. Check the static gain directly from the factored transfer function.
3. For fixed $s$, take the limit as $k_w\to\infty$. Explain why a very stiff tire makes $z(t)$ follow the prescribed road motion and compare the resulting chassis model with the moving-support problem.
4. Identify two physical effects omitted by the quarter-car model and explain a situation in which each could matter.
:::

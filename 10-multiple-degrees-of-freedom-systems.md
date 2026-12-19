# Multiple degrees of freedom systems

Few real engineering systems are as simple as a single mass attached to a spring and damper. Many have several components that can translate, rotate, or deform, so describing their motion requires more than one independent coordinate. We call these **multiple degrees of freedom (MDOF) systems**, where the number of degrees of freedom is the number of independent coordinates needed to specify the system's configuration. We have already encountered two examples in the modeling chapter: the flywheel–mass system requires both a rotation angle and a mass displacement, while the quarter-car suspension requires separate displacements for the wheel and chassis.

Larger engineering systems can have many more degrees of freedom:

| Engineering system | Motion represented by its degrees of freedom |
| --- | --- |
| An aircraft treated as a rigid body | Three position coordinates and three orientation angles describe its translation and rotation. |
| A flexible aircraft wing | Several coordinates describe bending and twisting along the span. |
| A spacecraft with flexible solar panels or booms | Coordinates describe the spacecraft's orientation and the deformation of its appendages. |
| A vehicle suspension | Coordinates describe chassis heave, pitch, and roll, together with the motion of the wheels. |

The analysis becomes more challenging because these degrees of freedom can be **coupled**: motion in one coordinate can affect the forces and motion associated with another. In the quarter-car model, for example, the suspension force depends on the relative displacement and velocity of the wheel and chassis. Moving either mass therefore affects both equations of motion. Adding more degrees of freedom can introduce more of these interactions, making separate scalar equations and repeated algebraic elimination increasingly cumbersome.

We therefore need a compact and mathematically convenient way to represent the coordinates, their interactions, and the applied inputs. By collecting coordinates into vectors and writing the equations of motion using matrices, we can describe a large coupled system in a form that is easier to organize, analyze, and simulate. This chapter develops that representation and then introduces **state-space form**, which expresses the dynamics as a system of first-order equations. For the mechanical models considered here, the state includes both the coordinates and their velocities.


For a review of matrix operations, block matrices, eigenvalues, and the matrix exponential used in this chapter, see the [linear algebra refresher](a06-linear-algebra.md).

## Motivation

### A two-mass approximation of a flexible beam

Consider a flexible beam fixed at one end and subjected to a transverse force. Different locations along the beam can move by different amounts, so one displacement does not describe its entire shape. A coarse lumped model represents portions of the beam's inertia by effective masses and uses springs and dampers to represent elastic restoring forces and energy dissipation.

As a starting point, retain two displacement coordinates and use the connected two-mass model in {numref}`fig-ch10-beam-two-mass`. The first mass is connected to a fixed support by a spring and damper in parallel; a second spring–damper pair connects the two masses. The input force $u(t)$ acts on $m_2$.

```{figure} figs/mdof-beam-two-mass-model.svg
:name: fig-ch10-beam-two-mass
:alt: A flexible cantilever beam with two transverse displacement coordinates is represented schematically by two effective masses. A spring and damper connect the first mass to a fixed support, and another spring and damper connect the two masses. An input force acts on the second mass.
:width: 100%
:align: center

A coarse two-coordinate model of a flexible beam. The chain is drawn horizontally; its coordinates represent transverse beam displacements. The masses, stiffnesses, and damping coefficients are effective model parameters.
```

Let $x_1(t)$ and $x_2(t)$ denote the displacements from static equilibrium, measured in the indicated positive directions. Assume small motions, linear springs, and viscous damping. Constant forces balanced at equilibrium have already been subtracted. The model has **two degrees of freedom**, because specifying one mass's position does not determine the other's.

### Write the coupled equations of motion

The first spring and damper depend on $x_1$ and $\dot{x}_1$, while the connecting pair depends on the relative displacement $x_2-x_1$ and relative velocity $\dot{x}_2-\dot{x}_1$. Define the signed force contributions by

```{math}
\begin{aligned}
F_{k1}&=k_1x_1, & F_{b1}&=b_1\dot{x}_1,\\
F_{k2}&=k_2(x_2-x_1), & F_{b2}&=b_2(\dot{x}_2-\dot{x}_1).
\end{aligned}
```

The connecting forces act with opposite signs on the two masses, as shown in {numref}`fig-ch10-two-mass-forces`.

```{figure} figs/mdof-two-mass-force-diagrams.svg
:name: fig-ch10-two-mass-forces
:alt: Signed force diagrams for two connected masses. The support spring and damper act to the left on mass one, while the connecting forces act to its right and to the left on mass two. The applied input force acts to the right on mass two.
:width: 100%
:align: center

Positive directions for the signed spring, damping, and input forces. A negative force value reverses its indicated direction.
```

Applying Newton's second law to each mass gives

```{math}
:label: eq-ch10-two-mass-force-balances

\begin{aligned}
m_1\ddot{x}_1
&=-k_1x_1-b_1\dot{x}_1
+k_2(x_2-x_1)+b_2(\dot{x}_2-\dot{x}_1),\\
m_2\ddot{x}_2
&=-k_2(x_2-x_1)-b_2(\dot{x}_2-\dot{x}_1)+u.
\end{aligned}
```

Collecting the terms associated with each coordinate,

```{math}
:label: eq-ch10-two-mass-collected

\begin{aligned}
m_1\ddot{x}_1+(b_1+b_2)\dot{x}_1+(k_1+k_2)x_1
-b_2\dot{x}_2-k_2x_2&=0,\\
m_2\ddot{x}_2+b_2\dot{x}_2+k_2x_2
-b_2\dot{x}_1-k_2x_1&=u.
\end{aligned}
```

Each equation contains both coordinates. The input acts directly on $m_2$, but it also moves $m_1$ through the connecting spring and damper. This is the coupling that makes the model more involved than two independent single-mass systems.

### Try eliminating one coordinate

We can still use the scalar transfer-function approach developed earlier. Taking Laplace transforms with **zero initial state** gives

```{math}
\begin{aligned}
\bigl[m_1s^2+(b_1+b_2)s+k_1+k_2\bigr]X_1
-(b_2s+k_2)X_2&=0,\\
-(b_2s+k_2)X_1+\bigl[m_2s^2+b_2s+k_2\bigr]X_2&=U.
\end{aligned}
```

To keep the elimination readable, introduce the temporary abbreviations

```{math}
\begin{aligned}
D_1(s)&=m_1s^2+(b_1+b_2)s+k_1+k_2,\\
D_2(s)&=m_2s^2+b_2s+k_2,\\
H(s)&=b_2s+k_2.
\end{aligned}
```

The first equation gives $X_1=(H/D_1)X_2$. Substituting this into the second gives

```{math}
\left(D_2-\frac{H^2}{D_1}\right)X_2=U.
```

After rearranging, the two displacement transfer functions are

```{math}
\frac{X_1(s)}{U(s)}=\frac{H(s)}{\Delta(s)},
\qquad
\frac{X_2(s)}{U(s)}=\frac{D_1(s)}{\Delta(s)},
```

where

```{math}
\begin{aligned}
\Delta(s)={}&D_1(s)D_2(s)-H(s)^2\\
={}&\bigl[m_1s^2+(b_1+b_2)s+k_1+k_2\bigr]\\
&\quad{}\times\bigl[m_2s^2+b_2s+k_2\bigr]-(b_2s+k_2)^2.
\end{aligned}
```

Even with only two masses, eliminating one coordinate produces nested fractions and a fourth-order common denominator containing products of the model parameters. We can carry out the calculation, but the scalar expressions grow quickly as more coordinates are added. They also make the simple pattern of connections between neighboring masses harder to see.

### What changes when we add more masses?

A more detailed lumped model can retain three, four, or many more displacement coordinates along the beam. Each new mass adds an equation of motion and couples it to the equations for its neighbors. Before proceeding, use the two-mass equations to predict how that pattern extends.

```{exercise} Extend the chain
:label: ch7-n-chain-msd

Extend the model to a chain of $n$ masses. The first mass is connected to the fixed support by $k_1,b_1$; for $i\geq2$, the pair $k_i,b_i$ connects masses $i-1$ and $i$. The last mass has no connection beyond it, and the input $u(t)$ acts on that last mass.

1. Write the equations of motion for chains of three and four masses.
2. In the equation for an interior mass $m_i$, which displacement and velocity coordinates appear? What determines the coefficients of its own coordinate and those of its neighbors?
3. Extrapolate to $100$ masses. How many scalar equations are needed? Would you want to eliminate $99$ coordinates by successive substitution to obtain one transfer function?
4. What repeating arrangement of coefficients would let you organize all these equations without writing each one separately?
```

### Collect the equations in matrices

For the two-mass model, collect the displacement coordinates into the vector

```{math}
\mathbf{x}(t)=
\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}.
```

Its derivatives collect the corresponding velocities and accelerations. This is a **displacement-coordinate vector**; a first-order state representation will also include the velocities.

The coefficients in {eq}`eq-ch10-two-mass-collected` can now be arranged into matrices so that the two equations become one matrix-vector equation:

```{math}
:label: eq-ch7-two-msd-state-equation

M\ddot{\mathbf{x}}+C\dot{\mathbf{x}}+K\mathbf{x}=Bu,
```

with

```{math}
\begin{aligned}
M&=\begin{bmatrix}m_1&0\\0&m_2\end{bmatrix},
&
C&=\begin{bmatrix}b_1+b_2&-b_2\\-b_2&b_2\end{bmatrix},\\
K&=\begin{bmatrix}k_1+k_2&-k_2\\-k_2&k_2\end{bmatrix},
&
B&=\begin{bmatrix}0\\1\end{bmatrix}.
\end{aligned}
```

Here $M$ is the **mass matrix**, $C$ the **damping matrix**, $K$ the **stiffness matrix**, and $B$ describes where the input force acts. Multiplying out the first and second rows recovers the two scalar equations.

The matrix entries make the connection pattern visible. Each diagonal stiffness or damping entry collects the elements attached to that mass, while the off-diagonal entries contain the negative coefficients of the elements shared by two masses. For a chain, only neighboring masses are directly connected, so the stiffness and damping matrices have nonzero entries only on the main diagonal and the diagonals immediately beside it. Adding masses extends this pattern.

The same notation accommodates $n$ displacement coordinates and multiple inputs:

```{math}
:label: eq-ch7-general-2nd-order-dynamics

M\ddot{\mathbf{x}}+C\dot{\mathbf{x}}+K\mathbf{x}=B\mathbf{u}.
```

Now $M,C,K\in\mathbb{R}^{n\times n}$, and $B\in\mathbb{R}^{n\times m}$ for $m$ inputs. The number of scalar equations has not changed, but the vector and matrix representation organizes them in a compact form that preserves the coupling structure and supports systematic analysis.

We now have an **equation of motion** with the same form as those studied earlier, expressed using vectors and matrices to capture multiple degrees of freedom and their interactions. Our approach to analyzing the response and understanding the system's behavior will follow familiar ideas, but the algebra must account for these vector and matrix quantities. Dimensions must be compatible, the order of matrix multiplication matters, and operations that previously involved scalar division may now require solving a system of linear equations. Keeping these differences in mind will let us extend our earlier methods to systems with many variables.


## State-space dynamics

Recall from Chapter 1 when we introduced the notion of *state* as a minimal list of quantities that fully describes a dynamical system. How the state changes over time is described by a **first-order ordinary differential equation** $\dot{\mathbf{x}} = f(\mathbf{x}, \mathbf{u})$ where $f$ is vector-valued function which takes in state and control as inputs, and the control $\mathbf{u}$ is an external input into the system whose value can be chosen by, for example, a human or algorithm.
While the dynamics function $f$ can be generally complex and nonlinear, in this course, we are restricting our analysis to LTI systems as this class of system exhibits nice properties that make analysis and control synthesis tractable.
Thus we define LTI state space dynamics, which can be viewed as a generalized representation to many of the MSD systems we have seen so far.

:::{admonition} Definition (LTI state space dynamics)
:class: definition
The state-space representation for a linear time-invariant dynamical system is given by
```{math}
    :label: eq-ch7-state-space-dynamics

    \dot{\mathbf{x}} &= A\mathbf{x} + B\mathbf{u} \\
    \mathbf{y} &= C\mathbf{x} + D\mathbf{u}
```
where $x \in \mathbb{R}^{n}$ is the **state** of the system, $u \in \mathbb{R}^{m}$ is the system **input**, and $y \in \mathbb{R}^{p}$ is the system **output**.
- $A \in \mathbb{R}^{n \times n}$ is known as the **system matrix** (which governs the system's passive dynamics)
- $B \in \mathbb{R}^{n \times m}$ is known as the **control matrix** (which governs the system dynamics with respect to the control input)
- $C \in \mathbb{R}^{p \times n}$ is known as the **output matrix** (which governs the relationship between the state and the measured output)
- $D \in \mathbb{R}^{p \times m}$ is known as the **feedthrough matrix** (which governs the relationship between the input and output; often this is 0)

:::



We will now show how to obtain the solution for the state $\mathbf{x}$ from a first-principles approach. Once you understand how this solution is obtained, you can use it moving forward. We will use many of the operations introduced earlier, taking care to respect the dimensions of the vectors and matrices involved.

Taking the Laplace transform of both sides, we obtain:

$$
s X(s) - x_0 &= A X(s) + B U(s)\\
Y(s) &= C X(s) + D U(s)
$$

Rearrange the first equation:

```{margin} Matrix inverse, not scalar division
The quantity $sI-A$ is an $n\times n$ matrix, so we cannot divide by it as we would a scalar. Instead, multiply both sides **on the left** by $(sI-A)^{-1}$, wherever the inverse exists. The order matters because matrix multiplication is generally not commutative.
```

$$
(sI - A) X(s) = x_0 + B U(s)\\
\implies X(s) = (sI - A)^{-1} B U(s) + (sI - A)^{-1} x_0
$$

In the above, the first term is the response due to input and the second term is the response due to initial conditions.

Substituting $X(s)$ into the output equation:

$$
Y(s) = C X(s) + D U(s)\\
Y(s) = C \left[ (sI - A)^{-1} B U(s) + (sI - A)^{-1} x_0 \right] + D U(s)
$$

$$
\implies Y(s) = C (sI - A)^{-1} B U(s) + C (sI - A)^{-1} x_0 + D U(s)
$$


:::{admonition} Definition (Inverse Laplace of $(sI - A)^{-1}$)
:class: definition
```{math}
    (sI-A)^{-1} &= \frac{1}{s} \left(I - \frac{A}{s}\right)^{-1}\\
                &= \frac{I}{s} + \frac{A}{s^2} + \frac{A^2}{s^3} + \ldots\\
    \mathcal{L}^{-1}\lbrace (sI-A)^{-1} \rbrace &= I + tA + \frac{(tA)^2}{2!} + \ldots\\
    &= e^{At} \quad \text{(Matrix exponential)}
```

:::
To take the inverse Laplace transform of the input-dependent term, we use the **convolution property**. Since $\mathcal{L}^{-1}\{(sI-A)^{-1}\}=e^{At}$, the product $(sI-A)^{-1}BU(s)$ becomes the convolution of $e^{At}$ with $B\mathbf{u}(t)$. Inverting the remaining terms gives the initial-state contribution and direct feedthrough:

::::{margin} Recall the convolution property
For causal signals with Laplace transforms $F(s)$ and $G(s)$,

```{math}
\begin{aligned}
&\mathcal{L}^{-1}\{F(s)G(s)\}\\
&\quad=\int_0^t f(t-\tau)g(\tau)\,d\tau.
\end{aligned}
```

The same rule applies to compatible matrix and vector factors, preserving their multiplication order. Here the kernel is $e^{A(t-\tau)}$, and the input factor is $B\mathbf{u}(\tau)$.
::::

```{math}
    :label: eq-ch7-state-space-solution

\mathbf{x}(t) = \int_0^t e^{A(t-\tau)} B \mathbf{u}(\tau) d \tau + e^{A t} \mathbf{x}(0)\\
\mathbf{y}(t)=\int_0^t Ce^{A(t-\tau)} B \mathbf{u}(\tau) d \tau + Ce^{A t} \mathbf{x}(0) + D\mathbf{u}(t)\\

```


What have we shown? For any state space dynamics, the state (and output) at any time can be determined by the above equations which require knowledge of the system matrices, initial state, and control signal.


## Converting n-order systems into a first-order system

State-space dynamics use first-order derivatives, while the mechanical equations derived above contain second-order derivatives. We connect these representations through **state augmentation**: include additional variables in the state so that its derivative can be expressed using only the state and the input. For a higher-order scalar ODE, this means including the variable and its derivatives up to one order below the highest derivative.

For a mechanical model with $n$ displacement coordinates, include both the coordinates and their velocities:

```{math}
\mathbf{q}=\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix}
\in\mathbb{R}^{2n},
\qquad
\dot{\mathbf{q}}=\begin{bmatrix}\dot{\mathbf{x}}\\\ddot{\mathbf{x}}\end{bmatrix}.
```

Here $n$ counts the displacement coordinates, so the augmented state has $2n$ entries. For the two-mass system, $n=2$ and

```{math}
\mathbf{q}=\begin{bmatrix}x_1\\x_2\\\dot{x}_1\\\dot{x}_2\end{bmatrix},
\qquad
\dot{\mathbf{q}}=\begin{bmatrix}\dot{x}_1\\\dot{x}_2\\\ddot{x}_1\\\ddot{x}_2\end{bmatrix}.
```

### Obtain the acceleration equation

Start with the second-order equation of motion in {eq}`eq-ch7-general-2nd-order-dynamics`:

```{math}
M\ddot{\mathbf{x}}+C\dot{\mathbf{x}}+K\mathbf{x}=B\mathbf{u}.
```

Move the damping and stiffness terms to the right-hand side, then multiply **on the left** by $M^{-1}$, assuming the mass matrix is invertible:

```{math}
\begin{aligned}
M\ddot{\mathbf{x}}&=-K\mathbf{x}-C\dot{\mathbf{x}}+B\mathbf{u},\\
\ddot{\mathbf{x}}&=-M^{-1}K\mathbf{x}-M^{-1}C\dot{\mathbf{x}}+M^{-1}B\mathbf{u}.
\end{aligned}
```

This is the **bottom block row** of the first-order dynamics: it determines the derivatives of the velocity entries in $\mathbf{q}$. The stiffness and damping terms have negative signs because they were moved across the equality; the input term retains its positive sign. Keep the matrix products in the indicated order.

The **top block row** simply states that the derivative of displacement is velocity:

```{math}
\dot{\mathbf{x}}=0_{n\times n}\mathbf{x}+I_n\dot{\mathbf{x}}+0_{n\times m}\mathbf{u}.
```

### Assemble the block matrices

Stacking these two relations gives

```{math}
:label: eq-ch10-block-first-order

\dot{\mathbf{q}}=
\underbrace{\begin{bmatrix}
0_{n\times n}&I_n\\
-M^{-1}K&-M^{-1}C
\end{bmatrix}}_{A_q\,\in\,\mathbb{R}^{2n\times2n}}
\underbrace{\begin{bmatrix}\mathbf{x}\\\dot{\mathbf{x}}\end{bmatrix}}_{\mathbf{q}}
+\underbrace{\begin{bmatrix}0_{n\times m}\\M^{-1}B\end{bmatrix}}_{B_q\,\in\,\mathbb{R}^{2n\times m}}
\mathbf{u}.
```

These are **block matrices**: each displayed entry is itself a matrix. In $A_q$, the zero block, identity block, and the products $-M^{-1}K$ and $-M^{-1}C$ are all $n\times n$. Thus, two block rows and two block columns give an ordinary matrix with $2n$ rows and $2n$ columns. In $B_q$, both blocks are $n\times m$, so stacking them gives $2n$ rows and $m$ columns. We use the subscript $q$ to distinguish the augmented input matrix $B_q$ from the original force-distribution matrix $B$.

| Quantity | Size | Meaning |
| --- | --- | --- |
| $\mathbf{x}$, $\dot{\mathbf{x}}$ | $n\times1$ each | Displacement and velocity vectors |
| $\mathbf{q}$, $\dot{\mathbf{q}}$ | $2n\times1$ each | Augmented state and its derivative |
| $\mathbf{u}$ | $m\times1$ | Input vector |
| $M,C,K,M^{-1}$ | $n\times n$ each | Mechanical coefficient matrices and inverse mass matrix |
| $B$ | $n\times m$ | Input forces in the second-order equations |
| $A_q$ | $2n\times2n$ | First-order system matrix |
| $B_q$ | $2n\times m$ | First-order input matrix |

Multiplying out the top and bottom block rows of {eq}`eq-ch10-block-first-order` recovers $\dot{\mathbf{x}}$ and the acceleration equation, respectively. The full expression therefore has the standard form $\dot{\mathbf{q}}=A_q\mathbf{q}+B_q\mathbf{u}$, with both terms on the right having size $2n\times1$.

For the two-mass model with one applied force, $n=2$ and $m=1$. Substituting the matrices from {eq}`eq-ch7-two-msd-state-equation` makes the individual scalar entries explicit:

```{math}
:label: eq-ch10-two-mass-first-order

\begin{aligned}
A_q&=\begin{bmatrix}
0&0&1&0\\
0&0&0&1\\
-\dfrac{k_1+k_2}{m_1}&\dfrac{k_2}{m_1}&-\dfrac{b_1+b_2}{m_1}&\dfrac{b_2}{m_1}\\
\dfrac{k_2}{m_2}&-\dfrac{k_2}{m_2}&\dfrac{b_2}{m_2}&-\dfrac{b_2}{m_2}
\end{bmatrix},\\[6pt]
B_q&=\begin{bmatrix}0\\0\\0\\1/m_2\end{bmatrix}.
\end{aligned}
```

The system matrix is $4\times4$ and the input matrix is $4\times1$. The last two rows reproduce the force balances divided by their respective masses. Only the last entry of $B_q$ is nonzero because the input force acts directly on $m_2$; its effect on $m_1$ is transmitted through the coupled dynamics.

## From representation to system properties and responses

We have established a compact way to represent an MDOF system. We can now use that representation to examine its properties and predict its response: how the coordinates move over time, whether the motion decays or grows, and how the mass, damping, and stiffness affect that behavior. These are familiar questions from our earlier analysis of single-degree-of-freedom systems, but coupling means that the coordinates must now be considered together.

In this section, we use $\mathbf{x}$ to denote the **full state**. This is a choice of naming convention: $\mathbf{x}$ now represents the augmented state called $\mathbf{q}$ above, containing both the position and velocity variables for a second-order MDOF system. With $n$ degrees of freedom, this state has $2n$ entries. We also write $A$ and $B$ for the augmented state-space matrices previously denoted $A_q$ and $B_q$.

For the dynamics $\dot{\mathbf{x}}=A\mathbf{x}+B\mathbf{u}$, the solution derived in {eq}`eq-ch7-state-space-solution` becomes

```{math}
\mathbf{x}(t)=e^{At}\mathbf{x}(0)
+\int_0^t e^{A(t-\tau)}B\mathbf{u}(\tau)\,d\tau.
```

The first term describes the initial-state response, while the integral describes the forced response. This expression gives us a way to calculate the motion, but understanding the motion requires a closer look at the system matrix $A$. In particular, a coupled system can exhibit several characteristic patterns of motion, each with its own time dependence. An initial displacement or an applied force can excite more than one of these patterns, so the response of an individual coordinate may contain several contributions.

Our next step is to relate these patterns and their time dependence to the eigenvectors and eigenvalues of the system matrix. This will connect the vector and matrix representation to physical properties such as natural frequencies, decay rates, and stability, and help us interpret the response of the complete MDOF system.

### The characteristic equation and eigenvalues

Recall that a **transfer function** describes the relationship between an input and an output in the Laplace domain, assuming **zero initial state**. For a single input $u(t)$ and output $x(t)$, we previously wrote

```{math}
X(s)=G(s)U(s),
\qquad G(s)=\frac{X(s)}{U(s)}.
```

In our state-space notation, $\mathbf{x}$ denotes the full state and $\mathbf{y}$ denotes the selected output. Set $\mathbf{x}(0)=0$ and assume **$D=0$**, so that the output has no direct feedthrough from the input. The transformed equations then give

```{math}
:label: eq-ch10-state-space-transfer

\begin{aligned}
X(s)&=\underbrace{(sI-A)^{-1}B}_{G_x(s)}U(s),\\
Y(s)&=\underbrace{C(sI-A)^{-1}B}_{G(s)}U(s).
\end{aligned}
```

Thus, $G_x(s)$ maps the input to the state, while $G(s)$ maps the input to the selected output. With multiple inputs and outputs, these are **transfer matrices**: each entry describes an output-to-input relationship with the other inputs set to zero. We use matrix multiplication to express these relationships.

Both expressions contain $(sI-A)^{-1}$. From linear algebra, the inverse of a square matrix can be written using its determinant and adjugate:

```{math}
(sI-A)^{-1}=\frac{\operatorname{adj}(sI-A)}{\det(sI-A)},
```

where $\operatorname{adj}$ denotes the adjugate, the transpose of the cofactor matrix. Consequently,

```{math}
G(s)=\frac{C\operatorname{adj}(sI-A)B}{\det(sI-A)}.
```

The denominator here is a scalar polynomial, even though the numerator may be a matrix. If the state has $N$ entries, then $A\in\mathbb{R}^{N\times N}$ and $\det(sI-A)$ is a polynomial of degree $N$. For the augmented mechanical model, $N=2n$.

As in our earlier transfer-function analysis, the denominator identifies the values of $s$ at which poles can occur. The **characteristic polynomial of $A$** is $p_A(s)=\det(sI-A)$, and the state-space **characteristic equation** is

```{math}
:label: eq-ch10-characteristic-equation

\boxed{\det(sI-A)=0.}
```

This equation should look familiar from linear algebra. A value $s=\lambda$ satisfies $\det(\lambda I-A)=0$ precisely when $\lambda I-A$ is singular. There is then a nonzero vector $\mathbf{v}$ such that

```{math}
(\lambda I-A)\mathbf{v}=0
\quad\Longleftrightarrow\quad
A\mathbf{v}=\lambda\mathbf{v}.
```

This is the defining relationship for an **eigenvalue** $\lambda$ and its **eigenvector** $\mathbf{v}$. Therefore, **the characteristic roots, and the poles of $(sI-A)^{-1}$, are the eigenvalues of $A$**. When all state modes appear in the input–output transfer function, this gives the direct connection

```{math}
\boxed{\text{transfer-function poles}=\text{eigenvalues of }A.}
```

```{margin} What if a mode does not appear in the transfer function?
As noted in Chapter 4, pole–zero cancellations can hide internal dynamics from an input–output description. An eigenvalue may be absent from a reduced transfer function if the input cannot excite its mode or the selected output cannot reveal it. The characteristic equation $\det(sI-A)=0$ still includes that state mode.
```

Computing the eigenvalues of the system matrix therefore connects our MDOF state-space model to the pole-based analysis developed earlier. The eigenvectors provide additional information about how the state variables participate in each mode.

:::{admonition} Example: Recovering the mass–spring–damper characteristic equation
:class: example
:name: ch10-example-characteristic-equation

For $m\ddot{y}+b\dot{y}+ky=u$, take the state $\mathbf{x}=[y,\dot{y}]^T$. With $m>0$, its system matrix is

```{math}
A=\begin{bmatrix}0&1\\-k/m&-b/m\end{bmatrix}.
```

The characteristic polynomial is

```{math}
\det(sI-A)
=\det\begin{bmatrix}s&-1\\k/m&s+b/m\end{bmatrix}
=s^2+\frac{b}{m}s+\frac{k}{m}.
```

Setting this equal to zero and multiplying by $m$ gives $ms^2+bs+k=0$. This is the same characteristic equation obtained from the force-to-displacement transfer function

```{math}
G(s)=\frac{Y(s)}{U(s)}=\frac{1}{ms^2+bs+k}.
```

Here no factors cancel, so the transfer-function poles are exactly the eigenvalues of $A$.
:::

The **interpretation of the poles and eigenvalues remains the same as before**. A negative real part gives a decaying exponential contribution, a positive real part gives a growing contribution, and the magnitude of the imaginary part sets the angular frequency of an oscillatory contribution. The eigenvalues therefore tell us about the time behavior of the motion, just as poles did in the scalar models.

The main difference is that an MDOF response can combine several **modes**, or characteristic patterns of motion involving multiple coordinates. An eigenvalue determines the time dependence of its associated mode, while the corresponding eigenvector describes how the state variables participate in that pattern. A complex-conjugate eigenvalue pair together describes a real oscillatory mode. Consequently, the motion of one coordinate can contain contributions from several modes, each with its own decay rate and frequency. The next chapter on **modal decomposition** develops this connection and shows how to analyze these contributions separately.

### Analyzing the time response

The eigenvalues describe the time dependence that the system can exhibit. The actual response also depends on **how the system is initialized and how it is forced**. To understand those roles, return to the solution

```{math}
:label: eq-ch10-time-response-components

\mathbf{x}(t)=
\underbrace{e^{At}\mathbf{x}_0}_{\text{initial-state response}}
+\underbrace{\int_0^t e^{A(t-\tau)}B\mathbf{u}(\tau)\,d\tau}_{\text{forced response}},
\qquad \mathbf{x}_0=\mathbf{x}(0).
```

We continue to use $\mathbf{x}$ for the full state, including positions and velocities in the augmented mechanical model. Also retain $D=0$, so the measured output is $\mathbf{y}(t)=C\mathbf{x}(t)$.

#### What does the matrix exponential do?

The matrix $\Phi(t)=e^{At}$ is called the **state-transition matrix**. It propagates an initial state forward in time when the input is zero:

```{math}
\mathbf{x}_{\mathrm{initial}}(t)=\Phi(t)\mathbf{x}_0.
```

If the state has $N$ entries, $\Phi(t)$ is $N\times N$. Its exponential is defined by matrix products,

```{math}
\Phi(t)=I+At+\frac{A^2t^2}{2!}+\frac{A^3t^3}{3!}+\cdots.
```

We do not exponentiate the individual entries of $A$ separately. For example, when $A=0$, this definition gives $\Phi(t)=I$, so every initial-state component remains unchanged. The identities $\Phi(0)=I$ and $\dot{\Phi}(t)=A\Phi(t)$ ensure that $\Phi(t)\mathbf{x}_0$ satisfies both the differential equation and the initial condition.

The entries of $\Phi(t)$ describe how the initial-state components affect one another. In particular,

```{math}
x_{\mathrm{initial},i}(t)=\sum_{j=1}^{N}\Phi_{ij}(t)x_{0,j}.
```

Column $j$ is therefore the response to an initial state with a unit value in component $j$ and zeros elsewhere. Off-diagonal entries allow an initial displacement or velocity in one part of the system to produce motion in another. Thus, releasing one mass from an initial displacement can move both masses, even with no applied input.

The eigenvalues retain their earlier interpretation within this matrix solution. If $A\mathbf{v}=\lambda\mathbf{v}$, the series above gives $e^{At}\mathbf{v}=e^{\lambda t}\mathbf{v}$. An initial state aligned with a real eigenvector therefore keeps that pattern while its amplitude changes as $e^{\lambda t}$. Complex-conjugate contributions combine to give real oscillatory motion. The next chapter will show how to resolve a general initial state into modal contributions.

#### How does the input build the forced response?

At an earlier time $\tau$, the input contributes an incremental state change $B\mathbf{u}(\tau)\,d\tau$. The matrix $e^{A(t-\tau)}$ propagates that contribution over the remaining time from $\tau$ to $t$. The convolution integral in {eq}`eq-ch10-time-response-components` adds all these propagated contributions. The matrix $B$ determines where the input enters the state dynamics, and the system matrix $A$ determines how its effects spread through the coupled system.

The initial-state and forced contributions are added **component by component**. To obtain a particular measured output, apply $C$ to their sum. For the two-mass state $[x_1,x_2,\dot{x}_1,\dot{x}_2]^T$, for example, the first two entries give the displacement histories, while the last two give the velocity histories.

Removing the input does not generally stop the motion immediately. If the input becomes zero after time $T$, the subsequent response is

```{math}
\mathbf{x}(t)=e^{A(t-T)}\mathbf{x}(T),\qquad t\geq T.
```

The state at $T$ retains the effect of the earlier forcing and becomes the initial state for the remaining motion.

#### Constant inputs and the approach to equilibrium

For a constant input $\mathbf{u}_0$, an equilibrium state $\mathbf{x}_{\mathrm{eq}}$ satisfies

```{math}
0=A\mathbf{x}_{\mathrm{eq}}+B\mathbf{u}_0.
```

Subtract this balance from the state equation. The deviation $\mathbf{z}=\mathbf{x}-\mathbf{x}_{\mathrm{eq}}$ satisfies $\dot{\mathbf{z}}=A\mathbf{z}$, giving

```{math}
:label: eq-ch10-constant-input-response

\mathbf{x}(t)=\mathbf{x}_{\mathrm{eq}}
+e^{At}\bigl(\mathbf{x}_0-\mathbf{x}_{\mathrm{eq}}\bigr).
```

Thus, the motion about equilibrium follows the same initial-state dynamics. If every eigenvalue of $A$ has a negative real part, $e^{At}\to0$, and the response approaches $\mathbf{x}_{\mathrm{eq}}$. Its path to equilibrium can contain several decay rates and oscillation frequencies. An undamped system can instead continue oscillating about an equilibrium without settling there, just as in our earlier scalar models.

The two terms in {eq}`eq-ch10-time-response-components` have distinct limits in the stable case: the initial-state response tends to zero, while the forced response to the constant input tends to $\mathbf{x}_{\mathrm{eq}}$. The initial state affects the transient motion but not the final equilibrium for that input.

:::{admonition} Example: Separating the two-mass response
:class: example
:name: ch10-example-time-response

Use the connected two-mass model with

```{math}
m_1=m_2=1\text{ kg},\qquad
k_1=k_2=1\text{ N/m},\qquad
b_1=b_2=0.4\text{ N}\!\cdot\!\text{s/m}.
```

Initially, displace mass 1 by $0.1$ m, leave mass 2 at its reference position, and set both velocities to zero. At $t=0$, apply a constant force of $0.1$ N to mass 2. With $\mathbf{x}=[x_1,x_2,\dot{x}_1,\dot{x}_2]^T$, the state-space matrices and initial state are

```{math}
A=\begin{bmatrix}
0&0&1&0\\
0&0&0&1\\
-2&1&-0.8&0.4\\
1&-1&0.4&-0.4
\end{bmatrix},
\qquad
B=\begin{bmatrix}0\\0\\0\\1\end{bmatrix},
\qquad
\mathbf{x}_0=\begin{bmatrix}0.1\\0\\0\\0\end{bmatrix}.
```

These numerical entries use SI units, with the first two state components measured in metres and the last two in metres per second. Solving $A\mathbf{x}_{\mathrm{eq}}+B(0.1)=0$ gives

```{math}
\mathbf{x}_{\mathrm{eq}}=\begin{bmatrix}0.1\\0.2\\0\\0\end{bmatrix}.
```

The displacement equilibrium can also be checked from the static spring balance $K[x_{1,\mathrm{eq}},x_{2,\mathrm{eq}}]^T=[0,0.1]^T$. The two response contributions are

```{math}
\begin{aligned}
\mathbf{x}_{\mathrm{initial}}(t)&=e^{At}\mathbf{x}_0,\\
\mathbf{x}_{\mathrm{forced}}(t)&=\mathbf{x}_{\mathrm{eq}}-e^{At}\mathbf{x}_{\mathrm{eq}}.
\end{aligned}
```

Their sum is exactly {eq}`eq-ch10-constant-input-response`. In {numref}`fig-ch10-time-response-components`, the initial-state displacement curves start at $0.1$ m and $0$ m, while both forced-response curves start at zero. The solid curves show their sum. Coupling makes both masses move, and the displacement histories contain more than one oscillatory contribution. All eigenvalues have negative real parts, so the initial-state contribution decays and the total response approaches the equilibrium displacements of $0.1$ m and $0.2$ m.

```{figure} figs/mdof-time-response-components.svg
:name: fig-ch10-time-response-components
:alt: Two displacement histories for the connected two-mass system. Each panel separates the decaying initial-state response and the forced response to a constant force, with a solid curve showing their sum. Mass one approaches 0.1 metre and mass two approaches 0.2 metre.
:width: 100%
:align: center

Initial-state, forced, and total displacement responses. The matrix exponential propagates both the initial condition and the accumulated input effects; the total response is their componentwise sum.
```

:::

## Knowledge check

````{exercise} Knowledge check
:label: ch10-mdof-knowledge-check

1. Consider the expression for the output in the Laplace domain:

   ```{math}
   \begin{aligned}
   Y(s)={}&C(sI-A)^{-1}BU(s)\\
   &+C(sI-A)^{-1}x_0+DU(s).
   \end{aligned}
   ```

   Explain where each of the three terms comes from, relating it to the state equation $\dot{\mathbf{x}}=A\mathbf{x}+B\mathbf{u}$ and the output equation $\mathbf{y}=C\mathbf{x}+D\mathbf{u}$. Which terms make up the forced response, and which term is the initial-state response? Which terms vanish when $x_0=0$, when $U(s)=0$, or when $D=0$?

2. A mechanical model has three independent displacement coordinates. How many degrees of freedom does it have, and how many entries are needed in its augmented state? Why are the three positions alone generally insufficient to determine its future motion?

3. In the connected two-mass model, why do the stiffness and damping matrices contain off-diagonal terms? Explain the signs of those terms and the sums on the main diagonal. What pattern would you expect for a longer chain with connections only between neighbors?

4. Consider a three-DOF mechanical system with two inputs and two measured outputs. Give the sizes of $M$, the damping matrix $C$, $K$, the mechanical input matrix $B$, the augmented matrices $A_q$ and $B_q$, the output matrix $C_{\mathrm{out}}$, and the feedthrough matrix $D$. Here $C_{\mathrm{out}}$ denotes the output matrix to distinguish it from the damping matrix.

5. For an augmented state that stacks positions above velocities, explain why the top block row of the system matrix is $[0\;I]$. Derive the bottom blocks $-M^{-1}K$ and $-M^{-1}C$ from the second-order equation of motion. Why is the bottom input block $+M^{-1}B$?

6. When solving $(sI-A)X(s)=BU(s)$, why do we multiply by $(sI-A)^{-1}$ instead of using scalar division? On which side must the inverse be applied, and for which values of $s$ does it exist?

7. Why is $\det(sI-A)=0$ the characteristic equation of the state dynamics? Show how a nonzero vector satisfying $(\lambda I-A)\mathbf{v}=0$ connects a characteristic root to an eigenvalue and eigenvector of $A$.

8. Let

   ```{math}
   A=\begin{bmatrix}-1&0\\0&-3\end{bmatrix},
   \quad B=\begin{bmatrix}1\\0\end{bmatrix},
   \quad C=\begin{bmatrix}1&0\end{bmatrix},
   \quad D=0.
   ```

   Find the eigenvalues of $A$ and the transfer function $G(s)=C(sI-A)^{-1}B$. Does every eigenvalue appear as a pole of this transfer function? Explain how the input and output matrices affect the answer.

9. A four-state system has eigenvalues $-0.5\pm3i$ and $-2\pm5i$. What decay rates and oscillation frequencies do these pairs imply? Which contribution decays more slowly? Can the eigenvalues alone determine the amplitude of each mass's displacement response?

10. What does column $j$ of the state-transition matrix $\Phi(t)=e^{At}$ represent? Why does $A=0$ give $\Phi(t)=I$, rather than a matrix whose entries are all one? Explain why an initial displacement of one mass can produce motion in another.

11. In the forced-response integral, what do $B\mathbf{u}(\tau)\,d\tau$ and $e^{A(t-\tau)}$ represent? If the input is removed at time $T$, must the state become zero? Write the expression for the subsequent motion in terms of $\mathbf{x}(T)$.

12. For a constant input $\mathbf{u}_0$, how do you find an equilibrium $\mathbf{x}_{\mathrm{eq}}$? By introducing $\mathbf{z}=\mathbf{x}-\mathbf{x}_{\mathrm{eq}}$, derive {eq}`eq-ch10-constant-input-response`. What condition guarantees convergence to that equilibrium? What happens if the system starts exactly at $\mathbf{x}_{\mathrm{eq}}$, and is that initial condition sufficient to guarantee stability?
````

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **The output contains an input-driven contribution through the state, an initial-state contribution, and direct feedthrough from the input.**

   The term $C(sI-A)^{-1}BU(s)$ comes from the input's effect on the state through $B\mathbf{u}$. The factor $(sI-A)^{-1}$ accounts for the state dynamics governed by $A$, and $C$ maps the resulting state to the output.

   The term $C(sI-A)^{-1}x_0$ comes from the initial state $x_0=\mathbf{x}(0)$. It describes how that initial state evolves under $A$ and contributes to the output through $C$, even when the input is zero.

   The term $DU(s)$ comes directly from the output equation. It is the input's direct contribution to the output, without passing through the state dynamics.

   The **forced response** is $[C(sI-A)^{-1}B+D]U(s)$, combining the first and third terms. The **initial-state response** is the second term. Setting $x_0=0$ removes the second term; setting $U(s)=0$ removes the first and third; setting $D=0$ removes only the direct-feedthrough term.

2. **Three degrees of freedom and six state entries.** The augmented state contains three positions and three velocities. Two systems at the same positions but with different velocities generally evolve differently, so positions alone do not specify the initial state.

3. **The shared spring and damper exert forces that depend on relative motion.** Collecting terms gives negative off-diagonal coefficients for the neighboring coordinate, while each diagonal entry sums the coefficients of the elements attached to that mass. For a chain, the stiffness and damping matrices are tridiagonal: only the main diagonal and its two neighboring diagonals can be nonzero.

4. **The augmented state has six entries.** The dimensions are

   | Matrix | Size |
   | --- | --- |
   | $M,C,K$ | $3\times3$ each |
   | Mechanical input matrix $B$ | $3\times2$ |
   | $A_q$ | $6\times6$ |
   | $B_q$ | $6\times2$ |
   | $C_{\mathrm{out}}$ | $2\times6$ |
   | $D$ | $2\times2$ |

5. **The top row states that the derivative of position is velocity.** Multiplying the mechanical equation on the left by $M^{-1}$ and moving the stiffness and damping terms to the right produces the acceleration coefficients $-M^{-1}K$ and $-M^{-1}C$. The force term stays on the right with a positive sign, giving $+M^{-1}B$. Each block in the system matrix is $n\times n$, while each block in the augmented input matrix is $n\times m$.

6. **$sI-A$ is a matrix, so solving the equation requires a matrix inverse.** Apply the inverse on the left, giving $X(s)=(sI-A)^{-1}BU(s)$. The inverse exists when $\det(sI-A)\ne0$, so $s$ must not be an eigenvalue of $A$. Matrix factors cannot generally be reordered.

7. **The inverse $(sI-A)^{-1}$ has the characteristic polynomial $\det(sI-A)$ in its denominator.** A characteristic root $\lambda$ makes $\lambda I-A$ singular, so there is a nonzero vector $\mathbf{v}$ satisfying $(\lambda I-A)\mathbf{v}=0$. Rearranging gives $A\mathbf{v}=\lambda\mathbf{v}$, the eigenvalue–eigenvector relation.

8. **The eigenvalues are $-1$ and $-3$, but $G(s)=1/(s+1)$.** Here $(sI-A)^{-1}=\operatorname{diag}(1/(s+1),1/(s+3))$. The input acts only on the first state, and the output measures only that state. The second mode is therefore absent from the input–output transfer function, even though it remains part of the state dynamics and can have an initial-state response.

9. **The contributions have exponential envelopes $e^{-0.5t}$ and $e^{-2t}$, with angular frequencies $3$ and $5$ rad/s.** The first pair decays more slowly. Each conjugate pair describes a real oscillatory mode. Amplitudes depend on the eigenvectors, initial state, applied input, and how that input enters through $B$; a selected output also depends on $C$.

10. **Column $j$ is the zero-input response to a unit initial value in state component $j$, with all other components initially zero.** The matrix-exponential series uses matrix powers, so $A=0$ gives $e^{At}=I$. Off-diagonal entries of $e^{At}$ allow one initial-state component to affect others through coupling.

11. **$B\mathbf{u}(\tau)\,d\tau$ is an incremental input contribution to the state, and $e^{A(t-\tau)}$ propagates it to time $t$.** Removing the input leaves the state accumulated up to $T$. For $t\geq T$, the motion is $\mathbf{x}(t)=e^{A(t-T)}\mathbf{x}(T)$, which is generally nonzero.

12. **Solve $A\mathbf{x}_{\mathrm{eq}}+B\mathbf{u}_0=0$ for an equilibrium.** Subtracting this balance from the state equation gives $\dot{\mathbf{z}}=A\mathbf{z}$, with $\mathbf{z}(0)=\mathbf{x}_0-\mathbf{x}_{\mathrm{eq}}$. Therefore,

    ```{math}
    \mathbf{x}(t)=\mathbf{x}_{\mathrm{eq}}
    +e^{At}\bigl(\mathbf{x}_0-\mathbf{x}_{\mathrm{eq}}\bigr).
    ```

    If all eigenvalues have negative real parts, every initial deviation decays and the state converges to the equilibrium. Starting exactly at the equilibrium gives a constant state while the input remains $\mathbf{u}_0$, even for an unstable system. That one trajectory does not establish stability: stability concerns how deviations behave.
:::

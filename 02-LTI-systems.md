# Linear Time-Invariant Systems

As discussed in Chapter 1, we are restricting our focus to finite-dimensional **linear time-invariant (LTI)** dynamical systems. Recall that a dynamical system describes how a **state** $\mathbf{x}(t)\in\mathbb{R}^n$ evolves over time in response to inputs. The state collects the variables needed to predict the system's future behavior given its future inputs; for the mass–spring–damper system, these variables are position and velocity. In {eq}`eq-ch1-dynamics`, we wrote the general dynamics as

```{math}
\dot{\mathbf{x}}(t)=f\bigl(\mathbf{x}(t),\mathbf{u}(t),\mathbf{d}(t),t\bigr),
```

where $\dot{\mathbf{x}}(t)$ is the rate of change of the state, $\mathbf{u}(t)\in\mathbb{R}^m$ is the control input, $\mathbf{d}(t)\in\mathbb{R}^p$ is the disturbance input, and $f$ specifies how the state and inputs determine this rate of change. Given an initial state $\mathbf{x}(t_0)$ and the input signals, these dynamics determine how the state evolves.

For this chapter, we omit the disturbance input by setting $\mathbf{d}(t)=\mathbf{0}$. We use $\mathbf{u}(t)$ to denote the external input signal being studied, whether it is supplied by a human, a controller, or the environment; we do not model an additional, separate disturbance signal. For a time-invariant system, the dynamics have no explicit dependence on time, so we can write the reduced model as

```{math}
:label: eq-ch2-dynamics
\dot{\mathbf{x}}(t)=f\bigl(\mathbf{x}(t),\mathbf{u}(t)\bigr).
```

The state and input can still change with time; *time-invariant* means that the rule governing their evolution stays the same. For the linear systems considered here, $f$ is linear in the state and input. For example, the mass–spring–damper model has constant parameters $m$, $b$, and $k$, even though its displacement, velocity, and applied force vary with time.

While our definitions extend to systems with multiple inputs and outputs, we will initially consider one scalar input $u(t)$ and one observed quantity, called the **output**. Such a system is a **single-input, single-output (SISO)** system. Having a single output does not mean the state has only one component: we might observe only the position of a mass even though its state includes both position and velocity.

It is often helpful to view a dynamical system as an *input-output map* $T\{\cdot\}$ that transforms an input signal $u(t)$ into an output signal $x(t)=T\{u(t)\}$, where $t\geq 0$ denotes time. For the mass–spring–damper system, the input is the applied force and the output is the mass's displacement from equilibrium. We might apply a force for five seconds, then remove it and observe how the mass continues to move. The map $T\{\cdot\}$ captures the entire response, both while the force is applied and after it is removed.

Here, the scalar $x(t)$ denotes the observed output, while the bold symbol $\mathbf{x}(t)$ denotes the full state vector. To isolate the response to the input, we assume a zero initial state, $\mathbf{x}(0)=\mathbf{0}$, when using this LTI input-output map. For the mass–spring–damper system, this means the mass starts at equilibrium with zero velocity. We can represent the input-output relationship visually using a block diagram.

```{figure} figs/input-output-map.svg
:name: fig-ch2-input-output-map
:alt: An input signal u(t) enters the system block T through a right-pointing arrow. A second arrow carries the output x(t) = T{u(t)} out of the block.
:width: 100%
:align: center

The input-output map $T\{\cdot\}$ transforms the input signal $u(t)$ into the output signal $x(t)$. We assume zero initial state so that the output is due to the input alone.
```

The dynamics of the system governs what this input-output relationship looks like. Naturally, if the dynamics are "complex" then this relationship between the input $u(t)$ and output $x(t)$ is also complex, which can make analyzing the controlling (i.e.,selecting input $u(t)$ to make the output $x(t)$ behave a certain way) the system challenging.
However, if this relationship, or the input-output map $T\{\cdot\}$, satisfies a set of properties, then this can make analyzing and controlling the system tractable.

Specifically, we consider systems that are **linear time-invariant**.

:::{admonition} Definition (LTI systems)
:class: definition

An input-output map $T\{\cdot\}$ is **linear and time-invariant (LTI)** if it satisfies the three properties below. We consider the response from zero initial state and take signals to be zero for $t<0$.

**Homogeneity (scaling).** Scaling an input by any real constant $\alpha$ scales its output by the same constant. If $x(t)=T\{u(t)\}$, then

```{math}
T\{\alpha u(t)\}=\alpha x(t), \qquad \alpha\in\mathbb{R}.
```

**Additivity.** The response to a sum of inputs is the sum of their individual responses. If $x_1(t)=T\{u_1(t)\}$ and $x_2(t)=T\{u_2(t)\}$, then

```{math}
T\{u_1(t)+u_2(t)\}=x_1(t)+x_2(t).
```

Homogeneity and additivity together define **linearity** and give the **superposition principle**: for any real constants $\alpha$ and $\beta$,

```{math}
T\{\alpha u_1(t)+\beta u_2(t)\}=\alpha x_1(t)+\beta x_2(t).
```

**Time invariance.** Delaying an input delays its output by the same amount, without changing the output's shape or amplitude. If $x(t)=T\{u(t)\}$, then for any delay $\tau\geq 0$,

```{math}
T\{u(t-\tau)\}=x(t-\tau).
```

Thus, the system responds in the same way regardless of when the input is applied.
:::



<i class="fas fa-video"></i> Check out this [Youtube video](https://www.youtube.com/watch?v=3eDDTFcSC_Y) by Brian Douglas which offers a really nice visualization as to why LTI properties are nice!

## Examples of LTI systems

The LTI properties apply to both simple input-output rules and systems described by differential equations. In each example below, we check linearity and time invariance separately. Inputs and outputs are taken to be zero for $t<0$; systems with internal states start from rest.

:::{admonition} Example: Constant gain
:class: example
:name: ch2-example-constant-gain

Consider the system $x(t)=2u(t)$, which scales the input by a fixed factor. It is **linear** because

```{math}
T\{\alpha u_1(t)+\beta u_2(t)\}
=2\bigl(\alpha u_1(t)+\beta u_2(t)\bigr)
=\alpha x_1(t)+\beta x_2(t).
```

It is **time-invariant** because the response to $u(t-\tau)$ is $2u(t-\tau)=x(t-\tau)$. Scaling the input and shifting it in time therefore produce the corresponding scaling and shift of the output. This is an LTI system with no memory: its output depends only on the current input.
:::

:::{admonition} Example: Accumulating an input
:class: example
:name: ch2-example-integrator

Consider the accumulator, or **integrator**,

```{math}
x(t)=\int_0^t u(r)\,dr.
```

This is the solution of $\dot{x}(t)=u(t)$ with $x(0)=0$. For example, if $u(t)$ is velocity, $x(t)$ is displacement from the starting position. Unlike the constant-gain example, the output depends on the input's history.

The system is **linear** because integration preserves linear combinations:

```{math}
\int_0^t\bigl(\alpha u_1(r)+\beta u_2(r)\bigr)\,dr
=\alpha x_1(t)+\beta x_2(t).
```

To check **time invariance**, apply the delayed input $u(t-\tau)$ for $\tau\geq0$. For $t\geq\tau$, changing the integration variable gives

```{math}
\int_0^t u(r-\tau)\,dr
=\int_{-\tau}^{t-\tau}u(q)\,dq
=\int_0^{t-\tau}u(q)\,dq
=x(t-\tau).
```

The second equality uses $u(q)=0$ for $q<0$. For $t<\tau$, both the delayed-input response and the delayed original output are zero. The system is therefore time-invariant, and hence LTI.
:::

:::{admonition} Example: A linear ODE and the LTI property
:class: example
:name: ch2-problem-linear-ode-lti

Consider the system

```{math}
\ddot{x}(t)+4\dot{x}(t)+5x(t)=u(t),
\qquad x(0)=0,\quad \dot{x}(0)=0.
```

We can determine whether the input-output map is LTI without solving the differential equation explicitly.

**Check linearity.** Let $x_1(t)$ and $x_2(t)$ be the responses to $u_1(t)$ and $u_2(t)$, respectively, each from zero initial state. For arbitrary real constants $\alpha$ and $\beta$, define $y(t)=\alpha x_1(t)+\beta x_2(t)$. Substituting gives

```{math}
\begin{aligned}
\ddot{y}+4\dot{y}+5y
&=\alpha\bigl(\ddot{x}_1+4\dot{x}_1+5x_1\bigr)\\
&\quad+\beta\bigl(\ddot{x}_2+4\dot{x}_2+5x_2\bigr)\\
&=\alpha u_1+\beta u_2.
\end{aligned}
```

Also, $y(0)=\dot{y}(0)=0$. Thus, $y$ satisfies both the equation and the initial conditions for the combined input. By uniqueness of the solution, it is the response to that input, so the system is **linear**.

**Check time invariance.** For a delay $\tau\geq0$, define $y(t)=x(t-\tau)$, using the zero extension of $x$ before $t=0$. Because the coefficients are constant,

```{math}
\begin{aligned}
\ddot{y}(t)+4\dot{y}(t)+5y(t)
&=\ddot{x}(t-\tau)+4\dot{x}(t-\tau)+5x(t-\tau)\\
&=u(t-\tau).
\end{aligned}
```

Before the delayed input arrives, the system remains at rest. At $t=\tau$, the delayed response begins with $y(\tau)=x(0)=0$ and $\dot{y}(\tau)=\dot{x}(0)=0$. It therefore satisfies the conditions for the response to the delayed input. The system is **time-invariant**, and hence **LTI**.

The zero initial state matters: if both original responses had the same fixed nonzero initial state, their linear combination would generally have a different initial state. The full input-output map would then fail the linearity test, even though the differential equation is linear.

**Does every linear ODE define an LTI system?** Now replace the coefficient $4$ by $4+t$:

```{math}
\ddot{x}(t)+(4+t)\dot{x}(t)+5x( 1t)=u(t).
```

With zero initial state, the system is still **linear**: the superposition calculation works because $4+t$ is a prescribed coefficient independent of the input and output. It is, however, **time-varying**. Shifting the original equation gives

```{math}
\ddot{y}(t)+(4+t-\tau)\dot{y}(t)+5y(t)=u(t-\tau),
```

so substituting the shifted response into the unshifted governing equation yields

```{math}
\ddot{y}(t)+(4+t)\dot{y}(t)+5y(t)
=u(t-\tau)+\tau\dot{y}(t).
```

The extra term is generally nonzero. Thus, a delayed input does not simply produce a delayed output: this system is linear but not time-invariant. A linear ODE does **not** necessarily define an LTI system.
:::

## Building a response from impulses

Before deriving a general expression for the output, let us see what the LTI properties predict for a few brief inputs. We will model each input as an impulse and build the response by adding scaled, delayed copies of the response to a single impulse.

:::{admonition} Definition (Dirac delta function)
:class: definition

The **Dirac delta**, denoted $\delta(t)$, represents an idealized **unit impulse** applied at $t=0$. It is concentrated at a single instant and has unit area:

```{math}
\delta(t)=0\quad\text{for }t\neq 0,
\qquad
\int_{-\infty}^{\infty}\delta(t)\,dt=1.
```

One way to picture an impulse is as the limit of a rectangular pulse whose duration shrinks toward zero while its height increases, keeping its area equal to one. This idealization is useful for modeling a brief, sharp input, such as a tap on a vibrating structure.

Strictly speaking, $\delta(t)$ is a **generalized function**, or **distribution**, rather than an ordinary function with a well-defined height at $t=0$. Its defining feature is how it acts inside an integral: for a sufficiently smooth signal $g(t)$,

```{math}
\int_{-\infty}^{\infty}g(t)\delta(t-\tau)\,dt=g(\tau).
```

This is the **sifting property**: an impulse at $t=\tau$ picks out the value of the signal at that instant. The shifted impulse $\delta(t-\tau)$ still has unit area, while $A\delta(t-\tau)$ has area $A$. Thus, the strength of an impulse is specified by its area, rather than its height.
:::

Let $\tilde{x}(t)$ denote the **impulse response** of the system: the output produced by a unit impulse when the initial state is zero. In our input-output notation,

```{math}
\tilde{x}(t)=T\{\delta(t)\}.
```

We will consider a **causal** system, meaning that its output cannot depend on future inputs. In particular, $\tilde{x}(t)=0$ for $t<0$: the system cannot respond before the impulse is applied.

:::{admonition} Example: Four impulses and their combined response
:class: example
:name: ch2-four-impulses

Consider a system whose impulse response is

```{math}
\tilde{x}(t)=e^{-t}H(t),
```

where $H(t)$ is the unit step. A unit impulse at $t=0$ therefore produces an output that starts at one and decays exponentially. An impulse with area $a_i$ applied at time $\tau_i$ produces $a_i\tilde{x}(t-\tau_i)$: the same response, scaled by $a_i$ and shifted to begin at $\tau_i$.

Now apply four impulses with different areas at different times:

| Impulse $i$ | Time $\tau_i$ | Area $a_i$ |
| :--- | :--- | :--- |
| 1 | $0.5$ | $0.65$ |
| 2 | $1.5$ | $0.95$ |
| 3 | $2.5$ | $1.25$ |
| 4 | $3.5$ | $1.55$ |

The input is

```{math}
u_4(t)=0.65\delta(t-0.5)+0.95\delta(t-1.5)
+1.25\delta(t-2.5)+1.55\delta(t-3.5).
```

By homogeneity, time invariance, and superposition, the output from zero initial state is

```{math}
\begin{aligned}
x_4(t)&=\sum_{i=1}^{4}a_i\tilde{x}(t-\tau_i)\\
&=\sum_{i=1}^{4}a_i e^{-(t-\tau_i)}H(t-\tau_i).
\end{aligned}
```

Each contribution is zero before its impulse arrives. Afterward, it decays while later contributions are added on top of it. In the top row of {numref}`fig-ch2-impulse-superposition-limit`, the four colors match each input impulse to its individual response; the dark curve is their sum. For this chosen system, the output jumps when an impulse arrives, then decays until the next impulse. Other impulse responses can produce different shapes, but the same addition rule applies.
:::

### From four impulses to a continuous input

In the example above, we found the response to four separate impulses by adding their individual contributions. We now want to extend this idea to an input that varies continuously over a time interval, such as

```{math}
u(t)=\begin{cases}
0.5+0.3t,&0\leq t<4,\\
0,&\text{otherwise}.
\end{cases}
```

To build the output, we can borrow an idea from calculus: **approximating the area under a curve using rectangles**. We divide the time interval into smaller intervals, approximate the input on each one by a constant height, and add the resulting rectangle areas. As the number of rectangles increases and their widths approach zero, the sum approaches the integral.

Here, we take one additional step: replace each rectangle by an impulse with the **same area**. This gives us a finite collection of impulses whose responses we already know how to combine. For the input above, divide $[0,4]$ into $N$ equal intervals of width $\Delta\tau=4/N$. The rectangle over interval $i$ has height $u(\tau_i)$, evaluated at its midpoint $\tau_i=(i-\tfrac12)\Delta\tau$. We place an impulse at that midpoint with area

```{math}
a_i=u(\tau_i)\Delta\tau.
```

The factor $u(\tau_i)$ is the rectangle's height, and $\Delta\tau$ is its width. Their product represents the input accumulated over that interval. Taking $N=4$ gives exactly the four impulses in the example above. Taking $N=16$ or $N=64$ gives more closely spaced impulses, each with a smaller area. The corresponding impulse-train input and its output are

```{math}
u_N(t)=\sum_{i=1}^{N}u(\tau_i)\Delta\tau\,\delta(t-\tau_i),
\qquad
x_N(t)=\sum_{i=1}^{N}u(\tau_i)\tilde{x}(t-\tau_i)\Delta\tau.
```

The factor $\Delta\tau$ is essential, just as the rectangle width is essential when approximating an integral. As the intervals become narrower, each impulse's area shrinks. For this linear input, the midpoint rectangles—and therefore the impulses—have the same total area, $4.4$, at every refinement. Keeping the individual impulse areas fixed while adding more impulses would increase the total input strength instead of refining the approximation.

To calculate the output at time $t$, we weight each rectangle's area by $\tilde{x}(t-\tau_i)$, which describes how the system responds over the elapsed time since that impulse arrived. The expression for $x_N(t)$ is therefore a **Riemann sum**: it adds contributions of the form $u(\tau_i)\tilde{x}(t-\tau_i)\Delta\tau$. As $N\to\infty$ and $\Delta\tau\to 0$, this sum approaches the convolution integral.

The impulse train approximates the input through its accumulated effect, rather than by matching its value at every instant. In {numref}`fig-ch2-impulse-superposition-limit`, the output's jumps become smaller as the spacing decreases, and the summed response approaches the dashed continuous-input response. Just as increasingly narrow rectangles recover the area under a curve, increasingly closely spaced impulses recover the response to the input.

```{figure} figs/impulse-superposition-limit.svg
:name: fig-ch2-impulse-superposition-limit
:alt: Three rows compare 4, 16, and 64 impulses over the interval from 0 to 4. The arrows on the left encode impulse areas, which shrink as the spacing decreases. On the right, scaled exponential responses add to form the output. The summed output approaches a dashed continuous-input response as the number of impulses increases.
:width: 100%
:align: center

From finite superposition to a continuous-input response, using $\tilde{x}(t)=e^{-t}H(t)$. In the top row, each colored response corresponds to one of the four impulses. All impulse trains have the same total area, $4.4$. Arrow lengths indicate impulse areas, not finite signal heights. With smaller time steps, the summed output approaches the response to $u(t)=0.5+0.3t$ on $0\leq t<4$, with zero input outside this interval.
```

## Convolution integral

In the preceding section, we approximated an input by impulses whose areas matched the rectangles under its curve. Adding the corresponding responses gave a Riemann sum that approached the output as the time steps became smaller. We now make that limiting construction precise and derive the **convolution integral**. The same reasoning applies beyond our particular example: for a causal LTI system with zero initial state, we can build the response to a general input from scaled, shifted copies of its impulse response.

The Dirac delta's sifting property provides the continuous counterpart of the finite impulse train:

```{math}
u(t)=\int_{-\infty}^{\infty}u(\tau)\delta(t-\tau)\,d\tau.
```

Here, $\tau$ labels the time of each impulse, and $u(\tau)$ weights its contribution. The discrete impulse area $u(\tau_i)\Delta\tau$ from the previous section is replaced by the differential contribution $u(\tau)\,d\tau$ inside the integral.

For inputs for which the integral exists, we can build the output by adding the corresponding scaled and delayed impulse responses:

```{math}
\begin{aligned}
x(t)
&=T\left\{\int_{-\infty}^{\infty}u(\tau)\delta(t-\tau)\,d\tau\right\}\\
&=\int_{-\infty}^{\infty}u(\tau)T\{\delta(t-\tau)\}\,d\tau\\
&=\int_{-\infty}^{\infty}u(\tau)\tilde{x}(t-\tau)\,d\tau.
\end{aligned}
```

The second line uses linearity to combine the individual responses, and the third uses time invariance to replace each shifted impulse by its shifted response. Since our input is zero for $\tau<0$ and the system is causal, only impulses applied between $0$ and the observation time $t$ contribute. Thus, for $t\geq 0$,

```{math}
:label: eq-ch2-convolution-response
x(t)=\int_0^t u(\tau)\tilde{x}(t-\tau)\,d\tau
=(u*\tilde{x})(t).
```

This operation is called **convolution**, denoted by $*$. At time $t$, the factor $u(\tau)$ weights the input's contribution at each earlier time $\tau$, while $\tilde{x}(t-\tau)$ describes how that contribution evolves over the elapsed time $t-\tau$. The integral adds all these contributions to obtain the current output. Knowing the impulse response therefore lets us determine the system's response to any input for which the convolution exists, provided the initial state is zero.

:::{admonition} Definition (Convolution)
:class: definition
The **convolution** of two causal signals $g(t)$ and $h(t)$ is a new signal, denoted $g*h$. Since both signals are zero for $t<0$, their convolution is also zero for $t<0$ and is defined for $t\geq 0$ by

```{math}
(g*h)(t)=\int_0^t g(\tau)h(t-\tau)\,d\tau,
```

provided the integral exists. Here, $\tau$ is the integration variable, while $t$ is the time at which we evaluate the resulting signal.
:::


```{exercise} Commutativity of convolution
:label: ch2-convolution-commutative
Show that convolution is **commutative**:

$$ (g*h)(t)=(h*g)(t). $$

In other words, interchanging the two signals does not change their convolution.
```

**Remark.** Convolution also appears in image processing and *convolutional neural networks* (CNNs). There, the signals vary over spatial coordinates rather than time, and a filter is applied across an image to detect features such as edges. The connection to LTI systems is that convolution with a fixed filter is linear and **translation-equivariant**: shifting the input shifts the output by the same amount. This is the spatial counterpart of time invariance.

Equivariance is different from **translation invariance**, where shifting the input leaves the output unchanged. If a cat moves five pixels to the right in an image, a convolutional feature map should shift with it; an image classifier, by contrast, should ideally still report "cat." Convolution supplies the equivariant operation, while other architectural choices help a network produce an approximately invariant classification. In practical CNNs, image boundaries, padding, and downsampling can affect exact equivariance.


## From convolution to the Laplace transform

The convolution integral gives us a systematic way to determine the output of an LTI system: once we know its impulse response, we can construct its response to any input for which the integral exists, assuming zero initial state. This is a powerful result, but evaluating the integral can still be difficult. Even when numerical computation is straightforward, a different input requires a new calculation.

We also want more than a time history for one particular input. Will the system's response decay or grow? Will it oscillate? How do its physical parameters affect its behavior? Ideally, we would like tools that reveal these properties and simplify the calculation of individual responses.

In calculus, a useful substitution can turn a difficult integral into a simpler one. A similar strategy motivates our next step: represent signals in a form that makes the operations we need easier to perform. The **Laplace transform** takes us from the time domain to the **$s$-domain**, where convolution becomes multiplication. In the next chapter, we will develop this transform and use it to turn differential equations into algebraic equations, providing a new way to calculate responses and understand system behavior.

```{exercise} Knowledge check
:label: ch2-knowledge-check

1. Can a single-input, single-output system have more than one state variable? Give an example.
2. If an LTI system produces $x(t)$ in response to $u(t)$, what is its response to $3u(t-2)$, assuming zero initial state? Which LTI properties justify your answer?
3. Does time invariance mean that the input and output must be constant in time? Explain.
4. What does the area of a Dirac impulse represent? Why do we describe an impulse by its area rather than its height?
5. What is an impulse response, and why is knowing it enough to determine an LTI system's response to other inputs, assuming zero initial state?
6. In the convolution integral, what do $u(\tau)$ and $\tilde{x}(t-\tau)$ represent? Why does the integral run from $0$ to $t$ for a causal system whose input begins at $t=0$?
7. A force is applied to a mass–spring–damper system and then removed. Must the displacement immediately become zero? Explain how the impulse response and the system's past inputs help determine what happens next.
8. If convolution already gives us the output, what do we gain by introducing the Laplace transform?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **Yes.** A mass–spring–damper system can have one force input and one position output, while its state contains both position and velocity.

2. **$3x(t-2)$.** Homogeneity scales the response by three, and time invariance delays it by two seconds.

3. **No.** Time invariance means that the system's governing rule stays the same; its inputs and outputs can vary with time.

4. **The area specifies the impulse's strength.** For a force input, it represents the momentum imparted. An ideal impulse has no ordinary finite height, so its area is the meaningful quantity.

5. **The impulse response is the output caused by a unit impulse from zero initial state.** Other inputs can be built from scaled, shifted impulses, whose responses combine through convolution.

6. **$u(\tau)$ weights the input contribution at time $\tau$, while $\tilde{x}(t-\tau)$ describes its response after the elapsed time $t-\tau$.** The limits include all past inputs since the input began, while causality excludes future inputs.

7. **No.** The mass can continue moving because it retains displacement and velocity. Convolution includes contributions from past inputs that can persist after the force is removed.

8. **The Laplace transform simplifies calculations and helps reveal system behavior.** It turns convolution into multiplication and constant-coefficient differential equations into algebraic equations.
:::

## Problems

For the algebraic input-output rules below, treat each equation as a rule defined for all real times $t$. Test the properties for arbitrary input signals, rather than for one particular choice of $u(t)$.

<!-- Adapted from AA312_2026/2025 material/hw1_2025.tex, Problem 1. -->
```{problem} Linearity of input-output maps
:label: ch2-problem-linearity

For each input-output rule below, determine whether the system is **linear** with respect to the input $u(t)$.

1. $x(t)=3u(t)+5$.
2. $x(t)=[u(t)]^2$.
3. $x(t)=t\,u(t)$.
4. $x(t)=3u(t)$.

Justify each answer using homogeneity and additivity, or give a counterexample showing that one of these properties fails.
```

<!-- Adapted from AA312_2026/2025 material/hw1_2025.tex, Problem 2. -->
```{problem} Time invariance of input-output maps
:label: ch2-problem-time-invariance

For each input-output rule below, determine whether the system is **time-invariant**.

1. $x(t)=3u(t)+5$.
2. $x(t)=[u(t)]^2$.
3. $x(t)=t\,u(t)$.
4. $x(t)=\sin\bigl(u(t)\bigr)$.

Justify each answer by comparing the response to a shifted input $u(t-\tau)$ with the shifted original output $x(t-\tau)$. A time-invariant system must give the same result for every input and every time shift.
```

<!-- Adapted from AA312_2026/2025 material/hw1_2025.tex, Problem 3. -->
```{problem} Identifying LTI systems
:label: ch2-problem-identifying-lti

For each input-output rule below, determine whether the system is **linear and time-invariant (LTI)**.

1. $x(t)=[u(t)]^2-2u(t)$.
2. $x(t)=5u(t)$.
3. $x(t)=\lvert u(t)\rvert$.
4. $x(t)=u(t)\sin t$.

For each LTI system, show that both linearity and time invariance hold. For each system that is not LTI, identify at least one property that fails and demonstrate the failure with a calculation or counterexample.
```

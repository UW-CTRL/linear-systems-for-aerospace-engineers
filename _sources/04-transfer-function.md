# The Transfer Function


In the previous two chapters, we described an LTI system through its impulse response and used the Laplace transform to simplify the calculation of its output. We now bring these ideas together in the **transfer function**, which represents the system's input-output behavior in the $s$-domain.

Recall that, for a causal LTI system with zero initial state, the output is the convolution of the input with the impulse response. From this point onward, we will denote the impulse response by $g(t)$, replacing the notation $\tilde{x}(t)$ used earlier. Thus,

```{math}
x(t)=(u*g)(t)=\int_0^t u(\tau)g(t-\tau)\,d\tau.
```

Applying the convolution theorem from Chapter 3 gives

```{math}
X(s)=U(s)G(s),\qquad G(s)=\mathcal{L}\{g(t)\}(s).
```

Solving this relation for $G(s)$ gives the system's **transfer function**: the ratio of the transformed **output to input**, with zero initial state. It depends on the system, rather than on the particular input we apply. Once $G(s)$ is known, we can calculate a response by multiplying it by the input transform $U(s)$ and taking the inverse Laplace transform. The impulse response $g(t)$ and transfer function $G(s)$ describe the same input-output behavior in two different domains.

The relationship is shown in {numref}`fig-ch4-transfer-function-block`, the $s$-domain counterpart of the input-output diagram in {numref}`fig-ch2-input-output-map`. Passing through the block now means multiplying the input transform by $G(s)$.

```{figure} figs/transfer-function-block.svg
:name: fig-ch4-transfer-function-block
:alt: The input transform U(s) enters the transfer-function block G(s), and the output transform X(s) = G(s)U(s) leaves it, assuming zero initial state.
:width: 100%
:align: center

The transfer function relates input and output in the $s$-domain. With zero initial state, $X(s)=G(s)U(s)$, so the output-to-input ratio is $G(s)=X(s)/U(s)$ wherever the ratio is defined.
```

:::{admonition} Definition (Transfer function)
:class: definition

For a causal, single-input, single-output LTI system with **zero initial state**, the **transfer function** is the ratio of the output's Laplace transform $X(s)$ to the input's Laplace transform $U(s)$:

```{math}
:label: eq-ch4-transfer-function-ratio
\boxed{G(s)=\frac{X(s)}{U(s)}}
\qquad\Longleftrightarrow\qquad
X(s)=G(s)U(s).
```

The ratio is interpreted wherever $U(s)\neq 0$. Here, $X(s)$ and $U(s)$ represent entire output and input signals in the $s$-domain. The transfer function describes the relationship between them independently of the chosen input. Equivalently, it is the Laplace transform of the impulse response:

```{math}
G(s)=\mathcal{L}\{g(t)\}(s).
```

For the finite-dimensional models considered in this course, $G(s)$ is a **rational function**:

```{math}
G(s)=\frac{N(s)}{D(s)},
```

where $N(s)$ and $D(s)$ are polynomials. After canceling any common factors:

- The roots of $N(s)$ are the **zeros** of the transfer function.
- The roots of $D(s)$ are its **poles**.
- The equation $D(s)=0$ is the **characteristic equation** associated with the reduced transfer function.

A transfer function is **proper** if $\deg N\leq\deg D$, and **strictly proper** if $\deg N<\deg D$. Strictly proper models have no direct, instantaneous feedthrough from input to output; proper models with equal numerator and denominator degrees can include such a contribution.
:::


```{note}
The transfer function describes the response to the input from **zero initial state**. If the initial state is nonzero, we account for its contribution separately; the transfer function itself does not change.
```

## Obtaining and using a transfer function

To obtain a transfer function from a linear differential equation with constant coefficients:

1. **Identify the input and output.** In our notation, these are $u(t)$ and $x(t)$, respectively.
2. **Set the initial state to zero.** For a second-order displacement model, this means $x(0)=0$ and $\dot{x}(0)=0$.
3. **Take the Laplace transform of the governing equation.** For example, with zero initial conditions, $\dot{x}(t)$ transforms to $sX(s)$ and $\ddot{x}(t)$ transforms to $s^2X(s)$. Keep $U(s)$ symbolic; there is no need to choose a particular input signal.
4. **Collect terms and isolate the output-to-input ratio.** Arrange the equation as $D(s)X(s)=N(s)U(s)$, then divide to obtain

```{math}
G(s)=\frac{X(s)}{U(s)}=\frac{N(s)}{D(s)}.
```

This procedure gives $G(s)$ directly, without first solving for $x(t)$. Once we choose an input, we use its transform to find $X(s)=G(s)U(s)$ and then invert $X(s)$ to obtain the response.

:::{admonition} Example: Transfer function and step response
:class: example
:name: ch4-transfer-function

Consider the system

```{math}
\ddot{x}(t)+4\dot{x}(t)+5x(t)=u(t).
```

**Find the transfer function.** Set $x(0)=0$ and $\dot{x}(0)=0$, then take the Laplace transform of the equation:

```{math}
s^2X(s)+4sX(s)+5X(s)=U(s).
```

Collecting terms gives $(s^2+4s+5)X(s)=U(s)$. Dividing by $s^2+4s+5$ gives $X(s)=U(s)/(s^2+4s+5)$, so the output-to-input ratio is

```{math}
G(s)=\frac{X(s)}{U(s)}=\frac{1}{s^2+4s+5}.
```

**Find the step response.** The response to a unit step input, starting from zero initial state, is called the **step response**. For $u(t)=H(t)$, the input transform is $U(s)=1/s$, and therefore

```{math}
X(s)=G(s)U(s)=\frac{1}{s(s^2+4s+5)}.
```

Use partial fractions and complete the square to match standard transform pairs:

```{math}
\begin{aligned}
X(s)
&=\frac{1}{5s}-\frac{s+4}{5(s^2+4s+5)}\\
&=\frac{1}{5s}
-\frac{1}{5}\frac{s+2}{(s+2)^2+1}
-\frac{2}{5}\frac{1}{(s+2)^2+1}.
\end{aligned}
```

Taking the inverse transform gives, for $t\geq 0$,

```{math}
x(t)=\frac{1}{5}\left[1-e^{-2t}\bigl(\cos t+2\sin t\bigr)\right].
```

The response starts at zero and approaches $1/5$ as the exponentially decaying terms vanish. The transfer function contains the system information; multiplying it by $1/s$ selects the response to a unit step.
:::

## Accounting for nonzero initial conditions

A system can move even when no input is applied. For example, a displaced mass attached to a spring begins moving when released. To describe a response with both an applied input and a nonzero initial state, we use linearity to separate the output into two contributions:

- The **forced response** $x_{\mathrm{forced}}(t)$ is produced by the input with all initial state variables set to zero. This is the contribution calculated using the transfer function.
- The **initial-state response** $x_{\mathrm{initial}}(t)$ is produced by the initial state with the input set to zero.

Their sum is the total response:

```{math}
x(t)=x_{\mathrm{forced}}(t)+x_{\mathrm{initial}}(t).
```

```{margin} What does homogeneous mean?
A linear differential equation is **homogeneous** when its external forcing term is zero. For example, $\ddot{x}+4\dot{x}+5x=0$ is homogeneous. Its solution can still be nonzero because of the initial displacement or velocity.
```

The initial-state response satisfies the homogeneous differential equation. The forced response satisfies the forced equation with zero initial conditions. Keeping these initial conditions explicit makes the decomposition unambiguous.

:::{admonition} Example: Separating forced and initial-state responses
:class: example
:name: ch4-transfer-function-initial-conditions

Consider the same system as in the previous example, now with a nonzero initial state:

```{math}
\ddot{x}(t)+4\dot{x}(t)+5x(t)=u(t),
\qquad x(0)=x_0,\quad \dot{x}(0)=v_0.
```

Our goal is to separate the response caused by the applied input from the response caused by the initial displacement and velocity.

**Transform the governing equation.** Retain the initial-condition terms when transforming the derivatives:

```{math}
\bigl[s^2X(s)-sx_0-v_0\bigr]
+4\bigl[sX(s)-x_0\bigr]+5X(s)=U(s).
```

Collecting the terms involving $X(s)$ gives

```{math}
(s^2+4s+5)X(s)=U(s)+(s+4)x_0+v_0.
```

**Separate the two contributions.** Dividing by $s^2+4s+5$ yields

```{math}
X(s)=\underbrace{\frac{U(s)}{s^2+4s+5}}_{X_{\mathrm{forced}}(s)}
+\underbrace{\frac{(s+4)x_0+v_0}{s^2+4s+5}}_{X_{\mathrm{initial}}(s)}.
```

The **forced response**, $X_{\mathrm{forced}}(s)=G(s)U(s)$, is the response to the input with zero initial state. The **initial-state response**, $X_{\mathrm{initial}}(s)$, is the response to $x_0$ and $v_0$ with no applied input. Setting $x_0=v_0=0$ removes the second term; setting $U(s)=0$ removes the first.

**Recover the initial-state response in time.** Complete the square in the denominator and rewrite the numerator to match the exponentially weighted cosine and sine pairs:

```{math}
X_{\mathrm{initial}}(s)
=x_0\frac{s+2}{(s+2)^2+1}
+(v_0+2x_0)\frac{1}{(s+2)^2+1}.
```

Taking the inverse transform gives

```{math}
x_{\mathrm{initial}}(t)=e^{-2t}\left[x_0\cos t+(v_0+2x_0)\sin t\right].
```

This expression has initial displacement $x_0$ and initial velocity $v_0$, and it decays to zero as $t\to\infty$.

**Combine the responses for a chosen input.** For a unit step, $u(t)=H(t)$, the forced response is the step response calculated in the previous example. Adding the initial-state contribution gives, for $t\geq 0$,

```{math}
\begin{aligned}
x(t)&=x_{\mathrm{forced}}(t)+x_{\mathrm{initial}}(t)\\
&=\frac{1}{5}\left[1-e^{-2t}\bigl(\cos t+2\sin t\bigr)\right]\\
&\quad+e^{-2t}\left[x_0\cos t+(v_0+2x_0)\sin t\right].
\end{aligned}
```

The forced contribution starts with zero displacement and velocity, so the total response satisfies $x(0)=x_0$ and $\dot{x}(0)=v_0$. The initial state changes the response, but the transfer function remains $G(s)=1/(s^2+4s+5)$: it is a property of the system, independent of how the motion begins.
:::

## The characteristic equation

A transfer function tells us more than how to calculate the response to a particular input. Its denominator also reveals the exponential and oscillatory terms that can appear in the system's impulse response. Recall that inverse transforms of terms such as $1/(s+a)$ and $\omega/((s+a)^2+\omega^2)$ produce decaying exponentials and exponentially weighted sinusoids. The roots of the denominator determine their rates of growth or decay and their oscillation frequencies.

:::{admonition} Definition (Characteristic equation)
:class: definition

For a rational transfer function $G(s)=N(s)/D(s)$ with common factors canceled, the associated **characteristic equation** is

```{math}
:label: eq-ch4-characteristic-equation
D(s)=0.
```

The polynomial $D(s)$ is the **characteristic polynomial** of the reduced transfer function, and its roots are the **poles**.
:::

A simple real pole $p$ contributes a term proportional to $e^{pt}$ to the impulse response. A complex-conjugate pair $p=\sigma\pm i\omega$ contributes terms of the form

```{math}
e^{\sigma t}\bigl(C_1\cos(\omega t)+C_2\sin(\omega t)\bigr).
```

The real part $\sigma$ sets the exponential growth or decay rate, while $\omega$ sets the oscillation frequency. Repeated poles can introduce additional factors such as $t$ or $t^2$. The numerator affects the coefficients of these terms and can cancel denominator factors, so we identify the poles only after simplifying the transfer function.

For example, the system studied above has characteristic equation $s^2+4s+5=0$, with poles $s=-2\pm i$. These poles explain the $e^{-2t}\cos t$ and $e^{-2t}\sin t$ terms in its responses.

```{margin} What if a factor cancels?
A pole–zero cancellation removes a mode from the transfer function's input-output description. The full system can still have internal motion associated with that mode. We will revisit this distinction when studying state-space models.
```

### Standard second-order system

Second-order models are particularly useful in vibration analysis because they connect physical parameters directly to the poles and the shape of the response. Consider the mass–spring–damper system introduced in Chapter 1. A mass $m>0$ moves horizontally, with displacement $x(t)$ measured from its unforced equilibrium position. A spring of stiffness $k>0$ and a viscous damper with coefficient $b\geq 0$ oppose its motion, while an external force $u(t)$ acts on the mass.

```{figure} figs/mass-spring-damper-introduction.svg
:name: fig-ch4-mass-spring-damper
:alt: A mass m on a frictionless surface is connected to a fixed wall by a spring k and damper b in parallel. Displacement x(t) and applied force u(t) are positive to the right.
:width: 100%
:align: center

The mass–spring–damper model connects inertia, damping, and stiffness to the coefficients of a second-order transfer function.
```

The equation of motion is $m\ddot{x}+b\dot{x}+kx=u(t)$. Taking its Laplace transform with zero initial conditions gives

```{math}
:label: eq-ch4-msd
G(s)=\frac{X(s)}{U(s)}
=\frac{1}{ms^2+bs+k}
=\frac{1/m}{s^2+(b/m)s+k/m}.
```

We can express this transfer function in the **standard second-order form**

```{math}
:label: eq-ch4-2nd-order-system
G(s)=K\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2},
```

where $\omega_n>0$ is the **undamped natural angular frequency**, $\zeta$ is the dimensionless **damping ratio**, and $K=G(0)$ is the **static gain**, also called the **DC gain**. For a stable system of this form, a unit step produces a response that approaches $K$ as $t\to\infty$.

Matching coefficients between {eq}`eq-ch4-msd` and {eq}`eq-ch4-2nd-order-system` gives

```{math}
\omega_n=\sqrt{\frac{k}{m}},
\qquad
\zeta=\frac{b}{2\sqrt{km}},
\qquad
K=\frac{1}{k}.
```

These expressions connect the model to its physical behavior: the ratio of stiffness to mass sets the undamped natural frequency, while the damping ratio measures the amount of damping relative to the critical value $b=2\sqrt{km}$.

The characteristic equation and its roots are

```{math}
s^2+2\zeta\omega_n s+\omega_n^2=0,
\qquad
s_{1,2}=-\zeta\omega_n\pm\omega_n\sqrt{\zeta^2-1}.
```

The damping ratio therefore determines the form of the natural response:

- **Overdamped, $\zeta>1$.** Two distinct negative real poles produce a combination of decaying exponentials, without sinusoidal oscillation.
- **Critically damped, $\zeta=1$.** A repeated pole at $s=-\omega_n$ produces terms of the form $(C_1+C_2t)e^{-\omega_n t}$. This is the boundary between oscillatory and nonoscillatory natural responses.
- **Underdamped, $0<\zeta<1$.** Complex-conjugate poles produce oscillations with an exponentially decaying amplitude. Their angular frequency is the **damped natural frequency**, $\omega_d=\omega_n\sqrt{1-\zeta^2}$, and the poles are $s=-\zeta\omega_n\pm i\omega_d$.
- **Undamped, $\zeta=0$.** The poles are $s=\pm i\omega_n$, giving sustained natural oscillations.
- **Negative damping, $\zeta<0$.** The poles have positive real parts, so nonzero natural responses grow. This case represents energy being supplied to the motion, rather than dissipated by a passive damper.

These descriptions concern the natural dynamics. An applied input can introduce additional behavior—for example, a sinusoidal force can drive oscillations even in an overdamped system.

```{exercise} Second-order impulse and step responses
:label: ch4-2nd-order-response

Consider the unit-static-gain transfer function

$$ G(s)=\frac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}. $$

Starting from zero initial state, find its impulse and unit-step responses for the damping regimes described above. Explain how the poles determine the qualitative behavior of each response.
```

## Knowledge check

```{exercise} Knowledge check
:label: ch4-knowledge-check

1. What is the transfer function in terms of $X(s)$ and $U(s)$? What assumption about the initial state is required for this ratio to describe the system?
2. How would you obtain the transfer function of $2\ddot{x}+6\dot{x}+8x=3u(t)$ without first solving for $x(t)$? What is $G(s)$?
3. Does a nonzero initial state change the transfer function? How would you use the forced and initial-state responses to find the total output?
4. For $G(s)=(s+2)/\bigl((s+2)(s+3)\bigr)$, what are the poles and zeros after cancellation? Is $s=-2$ a pole of the reduced transfer function?
5. If a transfer function has simple poles at $s=-2\pm 3i$, what exponential and oscillatory factors appear in its impulse response?
6. For $G(s)=9/(s^2+3s+9)$, identify $\omega_n$, $\zeta$, and $K$. Is the system overdamped, critically damped, or underdamped?
7. In the mass–spring–damper model, how does increasing $b$ while keeping $m$ and $k$ fixed affect $\omega_n$ and $\zeta$? Can an overdamped system still oscillate when driven by a sinusoidal input?
8. For the standard second-order model, when does the static gain $K=G(0)$ also equal the long-term response to a unit step from zero initial state? Does an undamped system necessarily settle to $K$?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **$G(s)=X(s)/U(s)$, with zero initial state.** It is the ratio of the transformed output to the transformed input, wherever the ratio is defined. Equivalently, $X(s)=G(s)U(s)$.

2. **Set the initial conditions to zero and take the Laplace transform.** This gives $(2s^2+6s+8)X(s)=3U(s)$, so $G(s)=3/(2s^2+6s+8)$.

3. **The transfer function does not change.** Calculate the forced response using $X_{\mathrm{forced}}(s)=G(s)U(s)$, calculate the initial-state response with the input set to zero, and add them: $x(t)=x_{\mathrm{forced}}(t)+x_{\mathrm{initial}}(t)$.

4. **The reduced transfer function is $G(s)=1/(s+3)$.** It has one pole at $s=-3$ and no finite zeros. The canceled factor at $s=-2$ is not a pole of the reduced transfer function, although the full system may have internal dynamics not visible in this input-output description.

5. **An exponential envelope $e^{-2t}$ and sinusoidal factors $\cos(3t)$ and $\sin(3t)$.** The real part sets the decay rate, and the imaginary part gives an angular frequency of $3$ radians per unit time.

6. **$\omega_n=3$, $\zeta=1/2$, and $K=1$.** Since $0<\zeta<1$, the system is underdamped. Its damped natural frequency is $\omega_d=3\sqrt{3}/2$.

7. **$\omega_n=\sqrt{k/m}$ stays the same, while $\zeta=b/(2\sqrt{km})$ increases.** An overdamped system has a nonoscillatory natural response, but a sinusoidal input can still drive an oscillatory forced response.

8. **For $\omega_n>0$ and $\zeta>0$, the poles lie in the open left half-plane and the unit-step response approaches $K$.** An undamped system generally retains oscillations and does not settle, even though $G(0)=K$ is finite.
:::

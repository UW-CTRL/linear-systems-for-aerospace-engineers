# The Laplace Transform

In the previous chapter, we used the impulse response to construct the output of an LTI system through convolution. This gives us a general expression for the response to an input, assuming zero initial state, but evaluating the convolution integral can be difficult. We now introduce a tool that simplifies this calculation and helps us analyze the differential equations governing the system.

The **Laplace transform** represents a time-domain signal $f(t)$ as a function $F(s)$ of a complex variable $s$. This representation is called the **$s$-domain**. As illustrated in {numref}`fig-ch3-laplace-solution-map`, we can find the output by following either of two routes: evaluate the convolution integral directly in the time domain along the upper route, or take the downward arrow into the $s$-domain and solve algebraically along the lower route. The latter works because convolution becomes multiplication, and derivatives become algebraic expressions involving $s$ and the initial conditions. As a result, a linear differential equation with constant coefficients can be transformed into an algebraic equation. After solving for the transformed output $X(s)$, we follow the upward arrow and apply the **inverse Laplace transform** to recover the time-domain response $x(t)$.

```{figure} figs/laplace-solution-map.svg
:name: fig-ch3-laplace-solution-map
:alt: Two routes to the output x(t). Evaluate a convolution integral in the time domain, or take the Laplace transforms of the input and impulse response, multiply them in the s-domain to find X(s), and apply the inverse Laplace transform to recover x(t).
:width: 100%
:align: center

Two routes to the same response. With zero initial state, we can evaluate the convolution integral in time or transform to the $s$-domain, solve algebraically, and transform back. Here, $\tilde{x}(t)$ is the impulse response and $\widetilde{X}(s)$ is its Laplace transform.
```

In this chapter, we will develop the transform properties and practical techniques needed to carry out these steps. We begin with the formal definition, then use transform tables and algebraic manipulation to calculate system responses.



:::{admonition} Definition (Laplace transform)
:class: definition

The **one-sided Laplace transform** of a time-domain signal $f(t)$, defined for $t\geq 0$, is the function $F(s)$ given by

```{math}
:label: eq-ch3-laplace
F(s)=\mathcal{L}\{f(t)\}(s):=\int_0^{\infty}f(t)e^{-st}\,dt,
```

for values of $s$ where the integral converges. Here, $s=\sigma+i\omega$ is a complex variable, with $\sigma,\omega\in\mathbb{R}$ and $i^2=-1$. The set of values of $s$ for which the transform exists is called its **region of convergence**. The term *one-sided* indicates that the transform uses the signal only from $t=0$ onward.

The **inverse Laplace transform** recovers the time-domain signal from $F(s)$, written $f(t)=\mathcal{L}^{-1}\{F(s)\}(t)$. Under the usual inversion conditions, at points $t>0$ where $f$ is continuous, it can be expressed as

```{math}
:label: eq-ch3-inverse-laplace
f(t)=\mathcal{L}^{-1}\{F(s)\}(t)
=\frac{1}{2\pi i}\lim_{T\to\infty}
\int_{\gamma-iT}^{\gamma+iT}F(s)e^{st}\,ds.
```

Here, $\gamma$ is a real constant chosen so that the vertical integration line $\operatorname{Re}(s)=\gamma$ lies in the region of convergence, to the right of all singularities of $F(s)$.
:::

In practice, we will usually find Laplace transforms and their inverses using **transform tables** and a few standard properties, rather than evaluating the integrals in {eq}`eq-ch3-laplace` and {eq}`eq-ch3-inverse-laplace` directly. These tables list familiar time-domain signals alongside their transforms, allowing us to reuse known results without deriving them each time. The {ref}`laplace-transform-reference` collects the pairs and properties used throughout this book. The complex-analysis techniques needed to evaluate the inverse-transform integral are beyond the scope of this course; our focus will be on using the transform to solve engineering problems.

Although its definition introduces another integral, the Laplace transform simplifies many calculations by turning operations in time into algebraic operations in the $s$-domain. In particular, **the transform of a convolution is the product of the individual transforms**. We can therefore replace a convolution integral with multiplication, then use techniques such as factoring, completing the square, and partial-fraction decomposition to put the result into a form we can invert using transform tables. The following theorem states this key property.


:::{admonition} Theorem (Laplace transform of convolution)
:class: definition

Let $f(t)$ and $g(t)$ be causal signals with Laplace transforms $F(s)=\mathcal{L}\{f(t)\}(s)$ and $G(s)=\mathcal{L}\{g(t)\}(s)$. Their convolution is

```{math}
(f*g)(t)=\int_0^t f(\tau)g(t-\tau)\,d\tau.
```

Then **convolution in the time domain corresponds to multiplication in the $s$-domain**:

```{math}
:label: eq-ch3-convolution-theorem
\mathcal{L}\{(f*g)(t)\}(s)=F(s)G(s),
```

for values of $s$ at which both transform integrals converge absolutely.
:::

The theorem gives us a practical alternative to evaluating a convolution integral directly. We first find the transforms of the two signals, multiply them, and simplify the product into a form we recognize from a transform table. Taking the inverse Laplace transform then gives the convolution in the time domain. The calculation still ends with a time-domain signal, but the intermediate work is algebraic.

For an LTI system with zero initial state, this means that the response $x(t)=(u*\tilde{x})(t)$ becomes $X(s)=U(s)\widetilde{X}(s)$, where $\widetilde{X}(s)$ is the transform of the impulse response. As shown in {numref}`fig-ch3-laplace-solution-map`, we transform the input and impulse response, calculate $X(s)$ by multiplication, and apply the inverse transform to recover $x(t)$. We can also obtain $X(s)$ by transforming the governing differential equation and solving the resulting algebraic equation. Both approaches let us work in the $s$-domain before returning to the time response we want to predict.

(worked-examples)=
## Worked examples

The following examples illustrate how transform pairs, linearity, and the exponential-shift property let us move between the time domain and the $s$-domain. All time-domain expressions below apply for $t\geq 0$.

:::{admonition} Example: Exponential decay
:class: example
:name: ch3-laplace-exp

Find the Laplace transform of $f(t)=e^{-at}$, where $a$ is real. When $a>0$, this signal decays exponentially.

Start with the transform pair $\mathcal{L}\{1\}(s)=1/s$. The **exponential-shift property** states that multiplying a signal by $e^{ct}$ replaces $s$ by $s-c$ in its transform. Taking $c=-a$ gives

```{math}
\mathcal{L}\{e^{-at}\}(s)
=\left.\frac{1}{s}\right|_{s\mapsto s+a}
=\frac{1}{s+a},\qquad \operatorname{Re}(s)>-a.
```

The sign matters: the factor $e^{-at}$ produces the shift $s+a$ in the denominator.

We can obtain the same result directly from the Laplace transform integral:

```{math}
\begin{aligned}
F(s)
&=\int_0^{\infty}e^{-at}e^{-st}\,dt\\
&=\int_0^{\infty}e^{-(s+a)t}\,dt\\
&=\lim_{R\to\infty}\left[-\frac{e^{-(s+a)t}}{s+a}\right]_0^R\\
&=\frac{1}{s+a},\qquad \operatorname{Re}(s)>-a.
\end{aligned}
```

The condition $\operatorname{Re}(s)>-a$ ensures that $e^{-(s+a)R}$ tends to zero as $R\to\infty$. Thus, evaluating the defining integral confirms both the transform and its region of convergence. The transform table and shift property let us reach this result without repeating the integration.
:::

:::{admonition} Example: Ramp signal
:class: example
:name: ch3-laplace-ramp

Find the Laplace transform of the ramp signal $f(t)=t$. We can obtain the result in two ways.

**Method 1: Use a transform pair.** For a nonnegative integer $n$,

```{math}
\mathcal{L}\{t^n\}(s)=\frac{n!}{s^{n+1}},\qquad \operatorname{Re}(s)>0.
```

Setting $n=1$ gives $\mathcal{L}\{t\}(s)=1/s^2$.

**Method 2: Use the integration property.** Since $t=\int_0^t 1\,d\tau$, and integration in time corresponds to division by $s$,

```{math}
\mathcal{L}\{t\}(s)
=\mathcal{L}\left\{\int_0^t 1\,d\tau\right\}(s)
=\frac{1}{s}\mathcal{L}\{1\}(s)
=\frac{1}{s^2},\qquad \operatorname{Re}(s)>0.
```

Both methods give the same result without evaluating the transform integral directly.
:::

:::{admonition} Example: Exponentially weighted ramp
:class: example
:name: ch3-laplace-2nd-ramp-exp

Find the Laplace transform of $f(t)=te^{at}$, where $a$ is real.

From the previous example, the transform of $t$ is $1/s^2$. Applying the exponential-shift property,

```{math}
\mathcal{L}\{e^{at}f(t)\}(s)=F(s-a),
```

with $f(t)=t$ gives

```{math}
\mathcal{L}\{te^{at}\}(s)
=\frac{1}{(s-a)^2},\qquad \operatorname{Re}(s)>a.
```

Here, the factor $e^{at}$ shifts both the transform expression and its region of convergence to the right by $a$ when $a>0$.
:::

:::{admonition} Example: Inverse transform using standard pairs
:class: example
:name: ch3-laplace-partial-fractions

Find the inverse Laplace transform of

```{math}
X(s)=\frac{5}{s+3}+\frac{2}{s^2+16}.
```

Rewrite each term to match a standard transform pair:

```{math}
\mathcal{L}\{e^{-at}\}(s)=\frac{1}{s+a},
\qquad
\mathcal{L}\{\sin(\omega t)\}(s)=\frac{\omega}{s^2+\omega^2}.
```

In particular, the sine pair requires a numerator of $\omega=4$, so we write

```{math}
X(s)=5\frac{1}{s+3}+\frac{1}{2}\frac{4}{s^2+4^2}.
```

By linearity, we can invert the terms separately:

```{math}
x(t)=5e^{-3t}+\frac{1}{2}\sin(4t).
```
:::

:::{admonition} Example: Partial fractions and completing the square
:class: example
:name: ch3-laplace-partial-fractions-complete-square

Find the inverse Laplace transform of

```{math}
X(s)=\frac{7}{(s+2)(s+1)}.
```

We will use two algebraic approaches to express $X(s)$ in terms of known transform pairs.

**Method 1: Partial fractions.** Write

```{math}
X(s)=\frac{A}{s+2}+\frac{B}{s+1}.
```

Multiplying through by $(s+2)(s+1)$ gives $7=A(s+1)+B(s+2)$. Setting $s=-2$ gives $A=-7$, and setting $s=-1$ gives $B=7$. Therefore,

```{math}
X(s)=-\frac{7}{s+2}+\frac{7}{s+1}
\quad\Longrightarrow\quad
x(t)=-7e^{-2t}+7e^{-t}.
```

**Method 2: Complete the square.** Rewrite the denominator as

```{math}
(s+2)(s+1)=s^2+3s+2
=\left(s+\frac{3}{2}\right)^2-\left(\frac{1}{2}\right)^2.
```

This resembles the transform pair for the hyperbolic sine:

```{math}
\mathcal{L}\{\sinh(at)\}(s)=\frac{a}{s^2-a^2},
\qquad a>0,\quad \operatorname{Re}(s)>a.
```

To match the numerator with $a=1/2$, factor out $14$:

```{math}
X(s)=14\frac{\frac{1}{2}}
{\left(s+\frac{3}{2}\right)^2-\left(\frac{1}{2}\right)^2}.
```

The shift $s+3/2$ corresponds to multiplication by $e^{-3t/2}$ in time. Taking the inverse transform gives

```{math}
x(t)=14e^{-3t/2}\sinh\left(\frac{t}{2}\right).
```

Using $\sinh(z)=(e^z-e^{-z})/2$, we recover

```{math}
14e^{-3t/2}\sinh\left(\frac{t}{2}\right)
=7e^{-t}-7e^{-2t}.
```

Both methods give the same response. Partial fractions are a natural choice when the denominator is already factored, while completing the square can reveal a useful standard transform pair.
:::

## Exercises

```{exercise} Second derivative
:label: ch3-laplace-2nd-derivative

Derive an expression for $\mathcal{L}\{f''(t)\}(s)$ in terms of $F(s)=\mathcal{L}\{f(t)\}(s)$ and the initial values $f(0)$ and $f'(0)$.
```

```{exercise} Time-weighted sine and cosine
:label: ch3-laplace-trig

Find the Laplace transforms of $t\cos(\omega t)$ and $t\sin(\omega t)$, where $\omega>0$ is constant.
```

```{exercise} Second-order initial-value problems
:label: ch3-laplace-2nd-ODE

Use the Laplace transform to solve each initial-value problem:

1. $\ddot{x}+5\dot{x}+6x=0$, with $x(0)=1$ and $\dot{x}(0)=1$.
2. $\ddot{x}+4\dot{x}+5x=0$, with $x(0)=1$ and $\dot{x}(0)=1$.
```

## Knowledge check

```{exercise} Knowledge check
:label: ch3-knowledge-check

1. What does the Laplace transform do to a time-domain signal $f(t)$? What does the inverse transform recover?
2. What does *one-sided* mean in the Laplace transform definition? Does using a one-sided transform require the initial state to be zero?
3. What is the region of convergence, and why does it matter? For $f(t)=e^{-2t}$, what is $F(s)$ and where does its defining integral converge?
4. How does the Laplace transform simplify a convolution integral? Does the convolution theorem also say that the transform of the pointwise product $f(t)g(t)$ is $F(s)G(s)$?
5. How do initial conditions enter the Laplace transform of a differential equation? Write the transform of $\ddot{x}(t)$ in terms of $X(s)$, $x(0)$, and $\dot{x}(0)$.
6. Given $\mathcal{L}\{t\}(s)=1/s^2$, what is the transform of $te^{-3t}$? Explain the sign of the shift in $s$.
7. Which transform pair would you use to invert $X(s)=6/\bigl((s+2)^2+9\bigr)$? What is the time-domain signal?
8. Why can partial fractions and completing the square give different-looking expressions for the same inverse transform? How could you check that the results agree?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **It maps $f(t)$ to a function $F(s)$ of the complex variable $s$.** The inverse transform recovers the time-domain signal $f(t)$.

2. **It uses the signal from $t=0$ onward.** It does not require zero initial state; nonzero initial conditions appear explicitly when transforming derivatives.

3. **The region of convergence is the set of $s$ values for which the transform integral exists.** It specifies where the transform representation is valid. Here, $F(s)=1/(s+2)$, with $\operatorname{Re}(s)>-2$ so that the integrand $e^{-(s+2)t}$ decays.

4. **Convolution in time becomes multiplication in the $s$-domain:** $\mathcal{L}\{f*g\}(s)=F(s)G(s)$. This identity applies to convolution, not to the pointwise product $f(t)g(t)$.

5. **Transforming derivatives produces terms involving the initial values.** In particular, $\mathcal{L}\{\ddot{x}(t)\}(s)=s^2X(s)-sx(0)-\dot{x}(0)$.

6. **$1/(s+3)^2$, with $\operatorname{Re}(s)>-3$.** Multiplication by $e^{-3t}$ replaces $s$ by $s+3$ in the original transform.

7. **Use the exponentially weighted sine pair.** Rewrite $X(s)=2\cdot 3/\bigl((s+2)^2+3^2\bigr)$ to obtain $x(t)=2e^{-2t}\sin(3t)$ for $t\geq 0$.

8. **Different algebraic forms can represent the same function.** Expand the hyperbolic or trigonometric expressions using standard identities, or take the Laplace transform of each result and verify that both give the original $X(s)$.
:::

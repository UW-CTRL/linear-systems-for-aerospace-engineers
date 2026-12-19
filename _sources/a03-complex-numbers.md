# Complex Numbers

Complex numbers provide a convenient way to describe oscillation, decay, and phase in linear systems. This appendix reviews the operations used throughout the book, particularly in Laplace transforms and frequency response. The two representations below describe the same number: **Cartesian form** makes its real and imaginary parts explicit, while **polar form** makes its magnitude and angle explicit.

## Complex numbers and the complex plane

A **complex number** is a number of the form

```{math}
z=a+ib,
\qquad a,b\in\mathbb{R},
\qquad i^2=-1.
```

The symbol $i$ is the **imaginary unit**, and the set of complex numbers is denoted by $\mathbb{C}$. The real and imaginary parts of $z$ are

```{math}
\operatorname{Re}(z)=a,
\qquad \operatorname{Im}(z)=b.
```

Both parts are real numbers: the imaginary part is $b$, rather than $ib$. A real number is a special case of a complex number with $b=0$.

We represent $z=a+ib$ as the point $(a,b)$ in the **complex plane**, with the real part on the horizontal axis and the imaginary part on the vertical axis. Equivalently, we can draw a vector from the origin to that point. Its length is the **magnitude**, or **modulus**, of $z$:

```{math}
|z|=\sqrt{a^2+b^2}.
```

The vector's angle, measured counterclockwise from the positive real axis, is denoted by $\angle z$. It is also called the **argument** of the complex number, or its **phase** when interpreting a frequency response.

```{figure} figs/complex_polar.png
:name: fig-appendix-complex-plane
:alt: A complex number z equals a plus i b is drawn as a vector in the first quadrant. Its horizontal and vertical components are a and b, its length is r, and its counterclockwise angle from the positive real axis is theta.
:width: 85%
:align: center

Cartesian and polar descriptions of the same complex number. The point has coordinates $(a,b)$, while the vector has length $r=|z|$ and angle $\theta=\angle z$.
```

## Complex conjugates

The **complex conjugate** of $z=a+ib$ is

```{math}
\bar z=a-ib.
```

Geometrically, conjugation reflects the point across the real axis. Multiplying a number by its conjugate gives a nonnegative real number:

```{math}
z\bar z=(a+ib)(a-ib)=a^2+b^2=|z|^2.
```

This identity is useful for division. Conjugates also let us extract the real and imaginary parts:

```{math}
\operatorname{Re}(z)=\frac{z+\bar z}{2},
\qquad
\operatorname{Im}(z)=\frac{z-\bar z}{2i}.
```

## Arithmetic in Cartesian form

Let $z_1=a_1+ib_1$ and $z_2=a_2+ib_2$, where all four components are real.

### Addition and subtraction

Combine the real parts and imaginary parts separately:

```{math}
z_1\pm z_2=(a_1\pm a_2)+i(b_1\pm b_2).
```

### Multiplication

Expand the product using the distributive property, then use $i^2=-1$:

```{math}
\begin{aligned}
z_1z_2
&=(a_1+ib_1)(a_2+ib_2)\\
&=(a_1a_2-b_1b_2)+i(a_1b_2+b_1a_2).
\end{aligned}
```

### Division

For $z_2\neq0$, multiply the numerator and denominator by $\bar z_2$. The denominator then becomes real:

```{math}
\begin{aligned}
\frac{z_1}{z_2}
&=\frac{z_1\bar z_2}{z_2\bar z_2}
=\frac{(a_1+ib_1)(a_2-ib_2)}{a_2^2+b_2^2}\\
&=\frac{a_1a_2+b_1b_2}{a_2^2+b_2^2}
+i\frac{b_1a_2-a_1b_2}{a_2^2+b_2^2}.
\end{aligned}
```

:::{admonition} Example: Dividing two complex numbers
:class: example

To express $(1+2i)/(3-i)$ in Cartesian form, multiply by the conjugate $3+i$:

```{math}
\frac{1+2i}{3-i}
=\frac{(1+2i)(3+i)}{(3-i)(3+i)}
=\frac{1+7i}{10}
=0.1+0.7i.
```
:::

## Polar form and Euler's formula

**Euler's formula** relates complex exponentials to sine and cosine:

```{math}
e^{i\theta}=\cos\theta+i\sin\theta,
```

where $\theta$ is measured in radians. A nonzero complex number can therefore be written in **polar form** as

```{math}
z=r(\cos\theta+i\sin\theta)=re^{i\theta},
\qquad r=|z|>0.
```

Comparing with $z=a+ib$ gives the conversion from polar to Cartesian form:

```{math}
a=r\cos\theta,
\qquad b=r\sin\theta.
```

For the reverse conversion, calculate

```{math}
r=\sqrt{a^2+b^2},
\qquad \theta=\angle z=\operatorname{atan2}(b,a).
```

The two-argument function $\operatorname{atan2}(b,a)$ uses the signs of both components to select the correct quadrant. The expression $\tan^{-1}(b/a)$ alone loses this information and is undefined when $a=0$.

Angles that differ by an integer multiple of $2\pi$ describe the same number because $e^{i(\theta+2\pi n)}=e^{i\theta}$. A common convention is to report a **principal angle** in $(-\pi,\pi]$. Other conventions are also valid, provided angles are compared consistently. For $z=0$, the magnitude is zero and the angle is undefined.

:::{admonition} Example: Choosing the correct quadrant
:class: example

For $z=-1+i$, the magnitude is $\sqrt{2}$ and the point lies in the second quadrant. Thus,

```{math}
\angle z=\frac{3\pi}{4},
\qquad z=\sqrt{2}\,e^{i3\pi/4}.
```

Using $\tan^{-1}(1/(-1))=-\pi/4$ would place the point in the fourth quadrant and give the wrong complex number.
:::

## Arithmetic in polar form

Cartesian form is convenient for addition and subtraction. Polar form is often simpler for products, quotients, and powers, especially when a transfer function contains several factors.

Let $z_1=r_1e^{i\theta_1}$ and $z_2=r_2e^{i\theta_2}$ be nonzero complex numbers.

### Multiplication and division

To multiply, multiply the magnitudes and add the angles:

```{math}
z_1z_2=r_1r_2e^{i(\theta_1+\theta_2)}.
```

To divide, divide the magnitudes and subtract the angles:

```{math}
\frac{z_1}{z_2}=\frac{r_1}{r_2}e^{i(\theta_1-\theta_2)}.
```

The angle sums and differences are understood modulo $2\pi$; they need not lie in the chosen principal interval until adjusted by a multiple of $2\pi$. Conjugation preserves the magnitude and reverses the angle:

```{math}
\bar z=re^{-i\theta}.
```

### Powers and square roots

For a positive integer $n$, raising $z=re^{i\theta}$ to a power gives

```{math}
z^n=r^ne^{in\theta}.
```

Conversely, each nonzero complex number has **two square roots**. The solutions of $w^2=z$ are

```{math}
w_1=\sqrt{r}\,e^{i\theta/2},
\qquad w_2=-\sqrt{r}\,e^{i\theta/2}.
```

Their angles differ by $\pi$, and squaring either gives $z$. For example, $-4=4e^{i\pi}$ has roots $2i$ and $-2i$. When the notation $\sqrt{z}$ denotes a single value, it conventionally means the **principal square root**, obtained using the principal angle above and choosing $w_1$. Zero has only the square root zero.

## Connection to frequency response

At a particular frequency, evaluating a real-coefficient transfer function at $s=i\omega$ generally produces a complex number. Write

```{math}
G(i\omega)=M(\omega)e^{i\phi(\omega)},
\qquad
M(\omega)=|G(i\omega)|,
\qquad
\phi(\omega)=\angle G(i\omega).
```

Multiplication by the complex sinusoid $e^{i\omega t}$ then gives

```{math}
G(i\omega)e^{i\omega t}
=M(\omega)e^{i(\omega t+\phi(\omega))}.
```

The magnitude scales the sinusoid's amplitude, and the angle shifts its phase. Euler's formula then lets us recover the real cosine response or the imaginary sine response. This is the complex-number calculation underlying the sinusoidal steady-state result in the [frequency-response chapter](07-frequency-response.md).

## Knowledge check

```{exercise} Knowledge check
:label: appendix-complex-knowledge-check

1. For $z=-1+i\sqrt{3}$, find its complex conjugate, magnitude, and principal angle. Write it in polar form.
2. If $z_1=2e^{i\pi/3}$ and $z_2=3e^{-i\pi/6}$, find the magnitude and angle of $z_1z_2$.
3. Use Euler's formula to simplify $e^{i\theta}+e^{-i\theta}$. Why is the result real?
4. A stable real LTI system has $G(i\omega)=2e^{-i\pi/4}$ at the input frequency. What is its steady-state response to $3\sin(\omega t)$?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **$\bar z=-1-i\sqrt{3}$, $|z|=2$, and $\angle z=2\pi/3$.** Thus $z=2e^{2\pi i/3}$. Its negative real part and positive imaginary part place it in the second quadrant.
2. **The magnitude is $6$, and the angle is $\pi/6$.** Magnitudes multiply and angles add, so $z_1z_2=6e^{i\pi/6}$.
3. **The sum is $2\cos\theta$.** The imaginary sine terms have opposite signs and cancel because the two exponentials are complex conjugates for real $\theta$.
4. **$6\sin(\omega t-\pi/4)$.** The magnitude multiplies the input amplitude, and the angle shifts its phase after the transient has decayed.
:::

# System identification

```{note}
Before starting this chapter, make sure you have a solid understanding of [Bode plots](08-bode-plot-sketching.md), particularly how gains, poles, and zeros contribute to the magnitude and phase plots. Here we will work backward from those plots to infer a transfer function, which will be challenging without a firm grasp of the sketching rules.
```

In many real-world engineering problems, the parameters needed to describe a system are unknown or known only approximately. An aircraft's lift and drag coefficients may need to be determined experimentally, a vehicle's mass may change with its payload, or the friction and damping parameters of a mechanism may be difficult to calculate. Even when we know the form of the governing equations, we often need to perform experiments and collect data to estimate the values that belong in those equations. **System identification** is the process of using measured system behavior to estimate a model and its parameters.

These estimates rely on physical principles that tell us how we expect the measurements to behave. For example, Newton's laws relate applied forces to motion, while spring and damping models describe how forces depend on displacement and velocity. Such relationships provide a model structure: they describe how the unknown parameters affect the response. Experimental measurements then help us determine parameter values that make the model agree with the observed behavior.

We begin by using what we know about the frequency response of LTI systems to guide that estimation. For a stable LTI system, a sinusoidal input produces a sinusoidal steady-state output at the same frequency. By measuring the output-to-input amplitude ratio and the phase shift after transients have decayed, we can estimate $G(i\omega)$ at the input frequency. Repeating this experiment over a range of frequencies lets us construct a **Bode plot from experimental data**. We then use its gain, slopes, corner frequencies, and phase transitions to infer a candidate transfer function and estimate its parameters. Instead of starting with a transfer function and predicting the response, we start with the measured response and work toward a transfer function, checking the resulting model against additional measurements.

We then consider a broader approach: choosing a model and using data to fit its parameters by minimizing prediction error. This connects system identification to **machine learning**. Our focus will be linear least squares, which gives a direct way to fit many useful engineering models and helps us understand what it means to learn a model from measurements.

## Inferring a transfer function from a Bode plot

There is no additional theory to develop in this section. The task depends on your familiarity with the Bode plot sketching rules: we now apply those rules in reverse. We will work through three examples, reading each plot from left to right and identifying the features that help us choose a transfer function.

Begin with the starting magnitude, magnitude slope, and phase. Then look for changes in slope and the corresponding phase transitions. A downward magnitude-slope change suggests a pole, while an upward change suggests a zero. The phase helps determine whether that root belongs in the LHP or RHP, once we account for the gain's sign and the other blocks already identified. For example, the LHP pole contributes a phase decrease, whereas the RHP-pole block used in Chapter 8 contributes an increase. A magnitude plot alone cannot distinguish them.

The plots below are idealized so that the features are easy to read. The dashed lines show the asymptotic magnitude and rough phase sketches used to interpret the smooth response curves. Our goal is a simple transfer function that agrees with **both** plots. After identifying its blocks, use a magnitude value to determine the gain, then check the complete model against the remaining features.

<!-- Adapted from module_02.pdf, PDF page 79 (slide 83). -->
::::{admonition} Example 1: A pole followed by a zero
:class: example
:name: ch9-example-pole-zero

Consider the magnitude and phase curves in {numref}`fig-ch9-sysid-pole-zero`.

```{figure} figs/sysid-pole-zero.svg
:name: fig-ch9-sysid-pole-zero
:alt: Bode response starting near one hundred decibels and zero degrees. Magnitude changes from flat to minus twenty decibels per decade at 0.01 radians per second, then becomes flat near forty decibels above ten radians per second. Phase decreases near the first corner and increases near the second.
:width: 100%
:align: center

An idealized response with corners at $0.01$ and $10$ rad/s. Read the starting values and the changes in magnitude slope and phase together.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Low frequencies | The magnitude is flat near $100$ dB and the phase is near $0^\circ$. | A finite positive low-frequency gain, with no net integrator or differentiator contribution. |
| Near $0.01$ rad/s | The magnitude slope changes from $0$ to $-20$ dB per decade, accompanied by a phase decrease. | An LHP pole at $s=-0.01$. |
| Between the corners | The magnitude falls at approximately $-20$ dB per decade, and the phase approaches $-90^\circ$ before the next transition becomes important. | The pole dominates this part of the response. |
| Near $10$ rad/s | The magnitude slope increases by $20$ dB per decade, becoming flat, while the phase rises. | An LHP zero at $s=-10$. A RHP zero would contribute a phase decrease instead. |
| High frequencies | The magnitude approaches $40$ dB and the phase returns toward $0^\circ$. | One pole and one zero give equal numerator and denominator degrees, consistent with a flat final magnitude. |

**Build the model.** The corner locations suggest

```{math}
G(s)=K\frac{s+10}{s+0.01},
```

with $K>0$ to give the observed low-frequency phase. To find $K$, convert the starting magnitude from decibels to a linear ratio:

```{math}
100=20\log_{10}|G(0)|
\quad\Longrightarrow\quad |G(0)|=10^5.
```

For frequencies well below $0.01$ rad/s, the model gives $G(i\omega)\approx K(10/0.01)=1000K$. Therefore $1000K=10^5$, so $K=100$. The identified transfer function, in unnormalized and normalized forms, is

```{math}
\boxed{G(s)=100\frac{s+10}{s+0.01}
=10^5\frac{1+s/10}{1+s/0.01}.}
```

The coefficient $100$ in the unnormalized form is different from the normalized gain $10^5$. Extracting the constants from the pole and zero factors accounts for that difference.

**Check the other end.** At high frequency, $G(i\omega)\approx100$, giving $20\log_{10}100=40$ dB and phase $0^\circ$. Both match the right-hand end of the plot.

::::

<!-- Adapted from module_02.pdf, PDF page 80 (slide 84). -->
::::{admonition} Example 2: An integrator changes the starting behavior
:class: example
:name: ch9-example-integrator-pole-zero

Now consider {numref}`fig-ch9-sysid-integrator-pole-zero`. The nonzero corners resemble those in the first example, but the starting slope and phase are different.

```{figure} figs/sysid-integrator-pole-zero.svg
:name: fig-ch9-sysid-integrator-pole-zero
:alt: Bode response starting at about one hundred eighty decibels at one ten-thousandth radian per second, with phase near minus ninety degrees. Magnitude initially falls at twenty decibels per decade, steepens to forty at 0.01 radians per second, and returns to twenty above ten. Phase falls toward minus one hundred eighty degrees and then returns toward minus ninety.
:width: 100%
:align: center

The initial magnitude slope and phase reveal a pole at the origin before either nonzero corner is reached.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Left edge, $\omega=10^{-4}$ rad/s | The magnitude is approximately $180$ dB, is already falling at $-20$ dB per decade, and the phase is near $-90^\circ$. | An integrator and a positive gain. The $180$ dB value is measured at a specified positive frequency, rather than being a finite static gain. |
| Near $0.01$ rad/s | The magnitude slope changes from $-20$ to $-40$ dB per decade, and the phase decreases further. | An additional LHP pole at $s=-0.01$. |
| Between the corners | The slope is approximately $-40$ dB per decade, and the phase approaches $-180^\circ$. | Two pole contributions are active: the integrator and the nonzero pole. |
| Near $10$ rad/s | The slope increases from $-40$ to $-20$ dB per decade, accompanied by a phase increase. | An LHP zero at $s=-10$. |
| High frequencies | The magnitude keeps falling at $-20$ dB per decade and the phase returns toward $-90^\circ$. | Two poles and one zero, consistent with one net pole at high frequency. |

**Build the model.** These features suggest

```{math}
G(s)=K\frac{s+10}{s(s+0.01)},
\qquad K>0.
```

There is a pole at the origin, so we cannot use $G(0)$ to find a finite starting level. Instead, use the magnitude at $\omega=10^{-4}$ rad/s. Since this frequency is well below $0.01$ rad/s,

```{math}
|G(i\omega)|\approx\frac{10K}{0.01\omega}
=\frac{1000K}{\omega}.
```

At $\omega=10^{-4}$, this becomes $10^7K$. Reading approximately $180$ dB from the plot gives

```{math}
10^7K\approx10^{180/20}=10^9,
\qquad K\approx100.
```

Thus, the inferred model is

```{math}
\boxed{G(s)=100\frac{s+10}{s(s+0.01)}
=10^5\frac{1+s/10}{s(1+s/0.01)}.}
```

**Check the other end.** At high frequency, $G(i\omega)\approx100/(i\omega)$. Its magnitude slope is $-20$ dB per decade and its phase is $-90^\circ$, matching the plot. The starting phase is also consistent: the normalized nonzero factors approach one, leaving the integrator's $-90^\circ$ contribution.

The integrator makes this model non-BIBO-stable. As discussed in Chapter 7, its algebraic frequency response still describes a sinusoidal particular response, although the complete response need not approach that sinusoid.

::::

<!-- Adapted from module_02.pdf, PDF page 81 (slide 85). -->
::::{admonition} Example 3: Two poles followed by a zero
:class: example
:name: ch9-example-two-poles-zero

The response in {numref}`fig-ch9-sysid-two-poles-zero` has three nonzero corners. Follow the **change** in slope at each one, rather than interpreting the total slope as a new block's contribution.

```{figure} figs/sysid-two-poles-zero.svg
:name: fig-ch9-sysid-two-poles-zero
:alt: Bode response starting near twenty decibels and zero degrees. Corners at two and two hundred radians per second change the magnitude slope to minus twenty and then minus forty decibels per decade. A corner at five thousand changes it back to minus twenty. Phase decreases across the two pole transitions, then rises toward minus ninety degrees.
:width: 100%
:align: center

Two downward slope changes and one upward change suggest two poles and a zero. The phase transitions determine their LHP or RHP interpretation.
```

**Interesting features, from left to right:**

| Feature | What we notice | What it suggests |
| --- | --- | --- |
| Low frequencies | The magnitude is flat near $20$ dB and the phase is near $0^\circ$. | A finite positive low-frequency gain of approximately $10$, with no net origin contribution. |
| Near $2$ rad/s | The magnitude slope changes from $0$ to $-20$ dB per decade, while the phase decreases. | An LHP pole at $s=-2$. |
| Near $200$ rad/s | The slope changes from $-20$ to $-40$ dB per decade, with another phase decrease. | A second LHP pole at $s=-200$. Its added slope is $-20$, not $-40$ dB per decade. |
| Near $5000$ rad/s | The slope increases from $-40$ to $-20$ dB per decade, while the phase is recovering toward $-90^\circ$. | An LHP zero at $s=-5000$. Its phase contribution is positive, even though the total phase remains negative. |
| High frequencies | The final slope is $-20$ dB per decade and the phase tends toward $-90^\circ$. | Two poles and one zero, consistent with the three identified corners. |

The phase transitions overlap: the second pole's transition spans approximately $20$ to $2000$ rad/s, while the zero's spans $500$ to $50{,}000$ rad/s. Thus, the combined phase need not turn upward exactly at the zero's corner. Look for its positive contribution within the overall trend, and check the sum of the proposed block phases.

**Build the model.** The corner frequencies and phase directions suggest

```{math}
G(s)=K\frac{s+5000}{(s+2)(s+200)},
\qquad K>0.
```

The starting magnitude gives $|G(0)|\approx10^{20/20}=10$. At frequencies well below $2$ rad/s,

```{math}
G(i\omega)\approx K\frac{5000}{2(200)}=12.5K.
```

Therefore $12.5K\approx10$, giving $K\approx0.8$. In unnormalized and normalized forms,

```{math}
\boxed{G(s)=0.8\frac{s+5000}{(s+2)(s+200)}
=10\frac{1+s/5000}{(1+s/2)(1+s/200)}.}
```

**Check the other end.** At high frequency, $G(i\omega)\approx0.8/(i\omega)$, giving the observed $-20$ dB-per-decade slope and $-90^\circ$ phase limit. Adding the two LHP-pole phase changes and the LHP-zero phase change gives $-90^\circ-90^\circ+90^\circ=-90^\circ$, so the root locations agree with the phase as well as the magnitude.

::::

<!-- Based on module_02.pdf, slides 100-123 (PDF pages 95-118). The machine-learning material begins on slide 105. -->
(ch9-machine-learning)=
## Machine learning and linear least squares

The Bode-plot approach uses a particular kind of experiment and a particular model description: we measure sinusoidal responses and infer a transfer function. More generally, we can collect measurements and ask: **what model best explains the relationship between the measured variables?** For example, we might estimate a sensor's calibration curve, an aerodynamic coefficient, or the coefficients in an equation of motion.

In machine learning, we choose a family of models and adjust its parameters using data. When each measured input is paired with a target output, this is called **supervised learning**. For a continuous-valued target, such as a displacement, force, or acceleration, the fitting task is called **regression**. Linear least squares is one of the simplest examples of this process.

### Data, predictions, and model choice

Suppose we have $N$ measured pairs

```{math}
\mathcal{D}=\{(x_1,y_1),\ldots,(x_N,y_N)\}.
```

Here $x_i$ is a measured predictor and $y_i$ is its corresponding target, also called a **label**. These variables depend on the experiment. For a scalar first-order model $\dot{x}=f(x)$, for instance, the data could consist of samples $(x_i,\dot{x}_i)$ with $y_i=\dot{x}_i$. We then learn to predict the rate of change from the current position. A second-order mechanical model will also require velocity and any applied input, as we will see below.

Let $f_{\boldsymbol{\theta}}$ be a model with unknown parameters collected in $\boldsymbol{\theta}$. Its prediction for sample $i$ is

```{math}
\widehat y_i=f_{\boldsymbol{\theta}}(x_i).
```

There are two decisions to make. First, choose the **model class**: a straight line, a polynomial, or another family of functions. Second, choose the parameter values within that class. A flexible model can describe more complicated relationships, but it can also fit measurement noise. A restrictive model may miss important behavior even after its parameters have been fitted as well as possible.

This is the **bias-variance tradeoff**. An overly restrictive model can have systematic prediction errors, or high bias. A model that changes substantially when the training data change has high variance. Our aim is a model that predicts reliably on additional measurements, not simply one that passes through every training point.

### Measure the prediction error

Define the residual for sample $i$ as the measured value minus the prediction:

```{math}
r_i=y_i-f_{\boldsymbol{\theta}}(x_i).
```

Adding the residuals directly would allow positive and negative errors to cancel. Instead, we square each residual and add the results. This gives the **least-squares loss**

```{math}
\ell(\boldsymbol{\theta};\mathcal{D})
=\sum_{i=1}^{N}\left[y_i-f_{\boldsymbol{\theta}}(x_i)\right]^2.
```

The data are fixed; the parameters are what we vary. Fitting, or **training**, the model means finding parameters that minimize this loss:

```{math}
\boldsymbol{\theta}^{\star}
=\operatorname*{arg\,min}_{\boldsymbol{\theta}}
\ell(\boldsymbol{\theta};\mathcal{D}).
```

Squaring also gives larger residuals more influence on the fit. A single large measurement error can therefore have a substantial effect. Dividing the loss by $N$ gives the mean squared error and produces the same minimizing parameters for a fixed dataset.

### Start with a straight line

Consider the one-parameter model

```{math}
f_\theta(x)=\theta x.
```

This model assumes that the relationship passes through the origin. We choose the slope $\theta$ to minimize

```{math}
\ell(\theta)=\sum_{i=1}^{N}(y_i-\theta x_i)^2.
```

Differentiate with respect to $\theta$ and set the result to zero:

```{math}
\frac{d\ell}{d\theta}
=-2\sum_{i=1}^{N}x_i(y_i-\theta x_i)=0.
```

Provided at least one $x_i$ is nonzero, we obtain

```{math}
\boxed{\theta^{\star}
=\frac{\sum_{i=1}^{N}x_i y_i}{\sum_{i=1}^{N}x_i^2}.}
```

The second derivative is $2\sum_i x_i^2>0$, so this is the unique minimum. If all the predictors are zero, changing the slope does not change any prediction, and the data cannot determine the slope.

<!-- Numerical example from module_02.pdf, slide 121 (PDF page 116). -->
::::{admonition} Example 4: Fit a slope to four measurements
:class: example
:name: ch9-example-least-squares

Fit $\widehat y=\theta x$ to the following data:

| $x_i$ | $y_i$ |
| ---: | ---: |
| $1$ | $2.10$ |
| $2$ | $3.95$ |
| $3$ | $6.05$ |
| $4$ | $7.98$ |

The required sums are

```{math}
\sum_i x_i^2=1^2+2^2+3^2+4^2=30,
```

and

```{math}
\sum_i x_i y_i
=1(2.10)+2(3.95)+3(6.05)+4(7.98)=60.07.
```

Thus,

```{math}
\boxed{\theta^{\star}=\frac{60.07}{30}\approx2.00233.}
```

The fitted line does not pass through every measurement. It minimizes the sum of squared residuals among all lines constrained to pass through the origin, as illustrated in {numref}`fig-ch9-least-squares`. The minimum loss is approximately $0.01524$ in squared output units.

```{figure} figs/sysid-least-squares.svg
:name: fig-ch9-least-squares
:alt: Four measurements close to a straight line through the origin. The left plot shows the least-squares fit with slope 2.00233; the right plot shows the positive and negative residuals for the four samples about a zero reference line.
:width: 100%
:align: center

A fitted model and its residuals. The residual plot makes the small differences between measurements and predictions easier to see.
```

::::

### More flexible models: linear in the parameters

A straight line through the origin is only one possible model. We can include an offset, curvature, or other known functional forms by writing

```{math}
f_{\boldsymbol{\theta}}(x)
=\sum_{j=0}^{p-1}\theta_j b_j(x),
```

where the $b_j$ are chosen **basis functions**, or features, and $p$ is the number of unknown coefficients. Once we choose the basis functions, their values at each measured $x_i$ are known.

| Model | Basis functions | Number of parameters |
| --- | --- | ---: |
| $\theta_1x$ | $x$ | $1$ |
| $\theta_0+\theta_1x$ | $1,x$ | $2$ |
| $\theta_0+\theta_1x+\theta_2x^2$ | $1,x,x^2$ | $3$ |
| $\theta_0+\theta_1\sin x+\theta_2\cos x$ | $1,\sin x,\cos x$ | $3$ |

The important requirement is **linearity in the unknown parameters**. A quadratic function of $x$ is still linear in its coefficients $\theta_0,\theta_1,\theta_2$. By contrast, $\sin(\theta_1x)$ is nonlinear in the unknown parameter $\theta_1$ and does not have this form.

```{note}
Linearity in the fitted parameters and linearity of a dynamical system are different properties. For example, $\dot{x}=\theta_1x+\theta_2x^2$ describes nonlinear dynamics, but fitting $\theta_1$ and $\theta_2$ from measured $(x,\dot{x})$ can still be a linear least-squares problem.
```

### Collect the measurements in matrices

Stack the target values into $Y$ and evaluate the basis functions to form the **design matrix** $X$:

```{math}
Y=\begin{bmatrix}y_1\\y_2\\\vdots\\y_N\end{bmatrix},
\qquad
X=\begin{bmatrix}
b_0(x_1)&\cdots&b_{p-1}(x_1)\\
b_0(x_2)&\cdots&b_{p-1}(x_2)\\
\vdots&&\vdots\\
b_0(x_N)&\cdots&b_{p-1}(x_N)
\end{bmatrix},
```

with parameter vector $\boldsymbol{\theta}=[\theta_0,\ldots,\theta_{p-1}]^T$. Each **row** of $X$ represents one measurement, and each **column** represents one basis function. The dimensions are

```{math}
\underbrace{Y}_{N\times1}
\approx
\underbrace{X}_{N\times p}
\underbrace{\boldsymbol{\theta}}_{p\times1}.
```

For a quadratic model, for example,

```{math}
X=\begin{bmatrix}
1&x_1&x_1^2\\
1&x_2&x_2^2\\
\vdots&\vdots&\vdots\\
1&x_N&x_N^2
\end{bmatrix}.
```

Usually, measurements contain noise and model error, so a single parameter vector will not satisfy every equation exactly. The residual vector is $\mathbf{r}=Y-X\boldsymbol{\theta}$. Its squared length is the sum of the squared residuals:

```{math}
\ell(\boldsymbol{\theta})
=\|Y-X\boldsymbol{\theta}\|_2^2
=(Y-X\boldsymbol{\theta})^T(Y-X\boldsymbol{\theta}).
```

:::{admonition} Definition (Linear least squares)
:class: definition
:name: ch9-linear-least-squares

Given a design matrix $X\in\mathbb{R}^{N\times p}$ and target vector $Y\in\mathbb{R}^{N}$, the **linear least-squares problem** is

```{math}
\min_{\boldsymbol{\theta}\in\mathbb{R}^{p}}
\|Y-X\boldsymbol{\theta}\|_2^2.
```

It selects coefficients for a model that is linear in those coefficients by minimizing the sum of squared prediction errors.
:::

### Derive the normal equations

Expanding the loss gives

```{math}
\ell(\boldsymbol{\theta})
=Y^TY-2\boldsymbol{\theta}^TX^TY
+\boldsymbol{\theta}^TX^TX\boldsymbol{\theta}.
```

The two cross terms combine because each is a scalar and they are transposes of one another. Taking the gradient with respect to the parameter vector yields

```{math}
\nabla_{\boldsymbol{\theta}}\ell
=-2X^TY+2X^TX\boldsymbol{\theta}.
```

Setting the gradient to zero gives the **normal equations**:

```{math}
\boxed{X^TX\boldsymbol{\theta}^{\star}=X^TY.}
```

The loss is a convex quadratic: for any vector $\mathbf{v}$, $\mathbf{v}^TX^TX\mathbf{v}=\|X\mathbf{v}\|_2^2\ge0$. Thus, a solution of the normal equations is a global minimum. If the columns of $X$ are linearly independent, then $X^TX$ is invertible and the minimizing parameter vector is unique:

```{math}
\boxed{\boldsymbol{\theta}^{\star}=(X^TX)^{-1}X^TY.}
```

For the one-parameter model, $X=[x_1,\ldots,x_N]^T$, so $X^TX=\sum_i x_i^2$ and $X^TY=\sum_i x_i y_i$. The matrix formula therefore recovers the slope formula derived above. For a reminder about transposes, dimensions, and inverses, see the [linear algebra appendix](a06-linear-algebra.md).

The normal equations can also be written $X^T\mathbf{r}=0$. At the optimum, the residual is orthogonal to every column of $X$. Geometrically, $X\boldsymbol{\theta}^{\star}$ is the closest vector to $Y$ within the column space of $X$.

### Why a pseudoinverse, and when is the fit unique?

With many measurements and only a few parameters, $X$ is tall. It has no ordinary matrix inverse, but we can still solve the least-squares problem. For full column rank, the matrix

```{math}
X^{\dagger}=(X^TX)^{-1}X^T
```

is the **Moore-Penrose pseudoinverse**, and $\boldsymbol{\theta}^{\star}=X^{\dagger}Y$. In this case, $X^{\dagger}X=I_p$, although $XX^{\dagger}$ generally is not $I_N$.

The number of measurements alone does not establish uniqueness. We need **independent information about all the parameters**:

- If $N>p$ and $X$ has full column rank, the least-squares fit is unique. An exact fit is possible when $Y$ lies in the column space of $X$; otherwise a nonzero residual remains.
- If $N=p$ and $X$ is invertible, the unique exact solution is $\boldsymbol{\theta}=X^{-1}Y$.
- If $X$ has dependent columns, some combinations of parameters cannot be distinguished by these data. This includes every case with $N<p$. The least-squares minimizer is then nonunique, and $(X^TX)^{-1}$ does not exist.

The pseudoinverse is also defined for rank-deficient matrices, using a more general construction. Then $X^{\dagger}Y$ selects the least-squares solution with the smallest Euclidean parameter norm. A selected solution does not establish that the measurements uniquely identify the physical parameters.

For example, when fitting $\theta_0+\theta_1x$, collecting every sample at $x=2$ produces identical rows $[1,2]$. We can estimate the combination $\theta_0+2\theta_1$, but cannot determine the offset and slope separately. Repeating that same measurement reduces some effects of random noise without providing the missing information about slope.

### Compute the fit in MATLAB

The inverse formula is useful for understanding the derivation. In numerical calculations, solve the least-squares problem directly rather than explicitly forming $(X^TX)^{-1}$. Forming $X^TX$ can make numerical conditioning worse, especially when columns have very different scales or are nearly dependent.

For a tall, full-column-rank design matrix, MATLAB's backslash operator computes a least-squares solution. The four-point example becomes

```matlab
x = [1; 2; 3; 4];
Y = [2.10; 3.95; 6.05; 7.98];
X = x;                       % Model: y_hat = theta*x
theta_hat = X \ Y;           % Approximately 2.00233
Y_hat = X*theta_hat;
residual = Y - Y_hat;
squared_error = residual.'*residual;
```

Changing the model means changing the columns of $X$. For an affine model, use `X = [ones(size(x)), x]`; for a quadratic, use `X = [ones(size(x)), x, x.^2]`. The corresponding parameter vectors contain two and three entries, respectively. If a minimum-norm solution is specifically needed for a rank-deficient problem, `pinv(X)*Y` expresses the pseudoinverse calculation.

### Connect the fit to an equation of motion

In dynamics learning, the target can be a measured or estimated time derivative. Consider the familiar forced mechanical model

```{math}
m\ddot{x}+b\dot{x}+kx=u(t),
```

where $u(t)$ is a calibrated applied force. Rearranging gives

```{math}
\ddot{x}=\theta_1x+\theta_2\dot{x}+\theta_3u,
\qquad
\theta_1=-\frac{k}{m},\quad
\theta_2=-\frac{b}{m},\quad
\theta_3=\frac{1}{m}.
```

Suppose samples at times $t_i$ provide $x_i=x(t_i)$, $v_i=\dot{x}(t_i)$, $a_i=\ddot{x}(t_i)$, and $u_i=u(t_i)$. We can fit these coefficients using

```{math}
Y=\begin{bmatrix}a_1\\\vdots\\a_N\end{bmatrix},
\qquad
X=\begin{bmatrix}
x_1&v_1&u_1\\
\vdots&\vdots&\vdots\\
x_N&v_N&u_N
\end{bmatrix},
\qquad
\boldsymbol{\theta}=\begin{bmatrix}\theta_1\\\theta_2\\\theta_3\end{bmatrix}.
```

Each sample supplies one acceleration equation. If the experiment provides independent information about the three coefficients, least squares estimates them. For a physically consistent fit with $\theta_3>0$, recover the mass, damping, and stiffness from

```{math}
m=\frac{1}{\theta_3},
\qquad b=-\frac{\theta_2}{\theta_3},
\qquad k=-\frac{\theta_1}{\theta_3}.
```

The experiment matters as much as the fitting formula. With $u_i=0$ for every sample, the last column of $X$ is zero, so the data cannot identify $\theta_3$. Free-motion measurements can reveal the ratios $k/m$ and $b/m$ when sufficiently informative, but cannot determine all three physical parameters independently. We need an informative, known force input to establish the mass scale.

Derivative measurements also require care. Numerically differentiating noisy position data can greatly increase the noise. Measurement errors in the predictors can also bias ordinary least-squares estimates, so filtering, independent sensors, or alternative identification methods may be needed. After fitting, check the parameter signs and compare the predicted time response with a separate experiment.

### Gradient descent and more complicated models

For a differentiable loss, **gradient descent** starts with an initial parameter guess and repeatedly steps opposite the gradient:

```{math}
\boldsymbol{\theta}^{(j+1)}
=\boldsymbol{\theta}^{(j)}
-\eta\,\nabla_{\boldsymbol{\theta}}\ell\left(\boldsymbol{\theta}^{(j)}\right),
\qquad \eta>0.
```

Here $j$ counts iterations and $\eta$ is the step size. A suitable step size is important: a large step can overshoot the minimum or cause divergence. For linear least squares, the loss is convex and we have direct solution methods, so iteration is not required. The gradient formula above nevertheless lets us apply gradient descent to the same problem.

Models that depend nonlinearly on their parameters often require iterative optimization. A neural network is one possible model class, with adjustable weights and nonlinear activation functions. Such models can represent complicated relationships, but training may involve a nonconvex loss, local minima, and sensitivity to initialization. Additional expressiveness also creates more opportunities to fit noise or behave poorly where measurements are sparse. We will focus here on models whose parameters can be fitted by linear least squares.

### Check whether the learned model is useful

Before accepting a fitted model, check the data coverage, the residuals, and predictions on measurements that were not used for fitting. A small training loss alone does not establish that the model will predict a new experiment well.

1. **Choose a model class** using the physics and the intended operating range. Include an offset only when it is appropriate to the measurement or model.
2. **Collect informative data** that vary the relevant predictors enough to distinguish the parameters.
3. **Construct the design matrix and solve** the least-squares problem, checking dimensions and rank.
4. **Inspect residuals and physical consistency.** Systematic trends can indicate missing physics; implausible parameter values can indicate poor excitation, noise, or an unsuitable model.
5. **Validate with separate data.** For time histories, a separate experimental run is especially useful because adjacent samples can be strongly related. Check both derivative predictions and simulated motion when learning dynamics, since small local prediction errors can accumulate over time.

This is the same experimental reasoning used with Bode plots: choose a model structure, estimate its parameters from measurements, and check whether it explains additional observations.

## Knowledge check

```{exercise} Knowledge check
:label: ch9-knowledge-check

1. In a sinusoidal experiment on a stable LTI system, what measurements let us estimate $G(i\omega)$? Why should we wait for the transient to decay?
2. At a corner frequency, the magnitude slope changes from $-20$ to $-40$ dB per decade. What additional building block does this suggest? If its phase contribution is a decrease, what root location is consistent with it?
3. Can a magnitude plot alone distinguish an LHP zero from an RHP zero at the same distance from the origin? What other information should we examine?
4. An idealized plot has a positive low-frequency gain of $20$ dB, an LHP pole at $-2$, and an LHP zero at $-20$, with no other factors. Write the inferred transfer function in normalized and unnormalized forms. What high-frequency magnitude should we expect?
5. What do an initial slope of $-20$ dB per decade and phase near $-90^\circ$ suggest? Why should we use a magnitude reading at a specified positive frequency to determine the gain in this case?
6. After assembling a candidate transfer function, what features should we check against the measurements? Why is matching one corner or one magnitude value insufficient?
7. In supervised regression, what are the data, labels, model parameters, and loss? What is adjusted during training?
8. Why can $\widehat y=\theta_0+\theta_1x^2$ be fitted by linear least squares even though it is a curved function of $x$? Does the same argument apply to $\widehat y=\sin(\theta_1x)$?
9. With $N=20$ samples and $p=3$ basis functions, state the dimensions of $X$, $Y$, and $\boldsymbol{\theta}$. Write the normal equations and the condition for a unique fit.
10. When fitting $\widehat y=\theta_0+\theta_1x$, why do repeated measurements at $x=2$ fail to determine the offset and slope separately?
11. In the mechanical dynamics-learning example, why can measurements with no applied force fail to identify $m$, $b$, and $k$ individually?
12. Why can a flexible model with a very small training loss still perform poorly on a new experiment? What should we check before using its predictions?
```

:::{admonition} Solutions: Knowledge check
:class: dropdown

1. **Measure the output-to-input amplitude ratio and phase shift at the input frequency.** These give the magnitude and phase of $G(i\omega)$. Waiting removes transient contributions that would distort the sinusoidal steady-state measurement.
2. **One additional first-order pole.** Its contribution changes the slope by $-20$, rather than by the total slope of $-40$ dB per decade. A phase decrease is consistent with an LHP pole after accounting for the other blocks.
3. **No.** Their magnitude contributions are identical for matching gain magnitudes. Examine the phase, including the gain's sign and contributions from the other factors: an LHP zero adds phase, while an RHP zero subtracts it.
4. **The low-frequency amplitude ratio is $10^{20/20}=10$.** Thus,

   ```{math}
   G(s)=10\frac{1+s/20}{1+s/2}
   =\frac{s+20}{s+2}.
   ```

   At high frequency, $G(i\omega)\to1$, giving a flat magnitude of $0$ dB and phase tending to $0^\circ$.
5. **An integrator with positive gain is a natural candidate.** It has no finite static gain at $\omega=0$. A magnitude reading at a known positive frequency lets us account for its $1/\omega$ dependence and estimate the gain.
6. **Check both magnitude and phase over the measured frequency range.** Compare starting values, slopes, corner locations, phase transitions, and high-frequency behavior, then test against additional measurements. Different collections of factors can match an isolated feature while disagreeing elsewhere.
7. **The data are paired predictors and targets, and the targets are the labels.** The model parameters are adjustable coefficients. Least squares uses the sum of squared residuals as its loss. Training adjusts the parameters while the supplied dataset remains fixed.
8. **It is linear in the unknown coefficients.** The chosen basis functions are $1$ and $x^2$, whose values are known at each sample. In $\sin(\theta_1x)$, the unknown parameter is inside the sine, so this linear-in-parameters representation does not apply.
9. **$X$ is $20\times3$, $Y$ is $20\times1$, and $\boldsymbol{\theta}$ is $3\times1$.** The normal equations are $X^TX\boldsymbol{\theta}=X^TY$. The fit is unique when all three columns of $X$ are linearly independent; having twenty samples alone does not guarantee this.
10. **Every row of $X$ is $[1,2]$.** Its columns are dependent. The predictions depend only on $\theta_0+2\theta_1$, so many different offset-slope pairs give exactly the same predictions at the measured input.
11. **The applied-force column of $X$ is zero.** The coefficient $1/m$ cannot be identified. Informative free-motion data may identify $b/m$ and $k/m$, but multiplying all three physical parameters by the same positive factor leaves those ratios unchanged.
12. **It may fit measurement noise or rely on relationships specific to the training experiment.** Examine residual patterns, data coverage, rank, and physical consistency, then evaluate predictions on separate measurements. For a learned dynamics model, also compare simulated trajectories with an independent experiment.
:::

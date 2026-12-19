# Introduction

Welcome to these course notes, which introduce the fundamental mathematical tools and techniques used to model and analyze linear time-invariant (LTI) dynamical systems. The concepts covered here form the foundation for a wide range of methods that are deeply embedded in science and engineering practice, including fields such as aeronautics, astronautics, electrical and communications engineering, synthetic biology, seismology, finance, robotics, and data science/machine learning. Mastery of these techniques equips you with a versatile toolkit for understanding, predicting, and shaping the behavior of complex systems across many domains.


In aerospace engineering, linear analysis serves as a foundational tool for modeling and understanding dynamical systems (we will discuss exactly what we mean by "dynamical systems" shortly). The ability to construct models and analyze their properties gives engineers critical insight into how a system will behave over time and how it will respond to external influences such as disturbances and vibrations. With these analytical tools, engineers are empowered to design solutions that are both high-performing and robust. In contrast, without reliable models and systematic analysis techniques, issues like vibrations and external disturbances can result in structural failures or instability in navigation and guidance systems.

In this introductory chapter, we will start by defining what a "model" means in the context of engineering. From there, we will build toward the key concept of a *linear time-invariant dynamical system*.

## What is a model?

Real-world phenomena are inherently complex. Consider examples such as weather patterns, fluid flow, aircraft motion, heat transfer, animal populations, or the spread of diseases. Countless factors influence system behavior, from atomic interactions up to external effects like the gravitational pull of the moon. How, then, do we go about describing and analyzing the current and future behavior of such phenomena?

The answer is: we use a **model**. A model is a mathematical representation of a phenomenon that you want to describe or understand. Ideally, a model should be:
- **Descriptive**: capturing the key attributes or features of interest.
- **Predictive**: allowing us to anticipate how these attributes change over time and space.

Models are fundamental to the engineering design process. As engineers, we rely on models to explain and predict system behavior, iterate on designs more rapidly (such as through computer simulations), and apply mathematical analysis to inform design decisions, specifications, and experiments. Conversely, we may sometimes wish to distill experimental data into a model when the underlying system is too complex to specify from basic principles, a process known as *system identification* (which we will briefly introduce later in the course). Models are also essential for *decision-making and control*: that is, shaping real-time system inputs so as to achieve desired behavior.

Having a model enables us to answer a variety of questions, such as:
- Are there underlying structures or patterns in how the phenomenon evolves?
- How sensitive is the behavior to environmental changes or disturbances?
- Does the system evolve chaotically, or in a stable way?
- How responsive is the system to different inputs?
- Does the system tend toward a particular equilibrium over time?
- How does the system respond when we introduce a controlled input?

As mentioned above, the real world is messy and complex. Describing every detail of a phenomenon is impossible as some aspects are poorly understood or fundamentally random. Does this mean modeling is a lost cause? Not at all! Instead, we accept that we cannot capture every detail and focus on creating models that are "good enough" for our engineering objectives. Even if you can come up with a very detailed and high-fidelity model, there would be computational costs associated with running the model to predict the behavior. This leads to the idea of **model abstraction**, deciding what details to capture, and which to ignore, based on the purpose of the model.

Choosing the right level of abstraction depends on your specific engineering task. Why do you need a model? For a high-precision tracking problem (like laser control), you might seek a detailed, accurate model. For quick, early-stage design calculations (such as sizing an aircraft wing), a simpler, more approximate model may suffice.

The illustration below highlights the process of abstracting away the unnecessary details of the real world (complicated boundary), arriving at a mathematical model that describes only the most relevant features of the phenomenon.

```{figure} figs/model_abstraction.png
:name: fig-ch1-model-abstraction
:alt: An irregular shape labeled Real world is transformed into a smooth ellipse labeled Model world, illustrating the simplification involved in mathematical modeling.
:align: center

Model abstraction: a mathematical model simplifies a complex real-world phenomenon, retaining the features relevant to the task while omitting unnecessary detail.
```

Ultimately, remember the famous quote from statistician George Box: "All models are wrong, but some are useful." No model can perfectly capture the full complexity of reality, but a well-chosen model can still provide valuable insights and reliable predictions.

:::{exercise} Deciding on the right level of abstraction

Pick an advanced topic you recently learned (e.g., orbital mechanics, thermodynamics, Bernoulli's principle, volume integrals, rocket equation). How would you explain this to a 5-year-old? A high schooler? A college freshman? An English major?
:::



## Dynamical Systems

Up to this point, we have used the terms "system" and "phenomena" somewhat interchangeably. Let's now clarify exactly what we mean by these words in the context of modeling.

Suppose we wish to model a particular phenomenon, like the motion of an aircraft, the population dynamics of wolves and rabbits in a forest, or the bending of an aircraft wing during flight. Within each phenomenon, there exists a set of critical quantities or variables that describe its essential characteristics. We call these quantities the **state**: the minimal set of variables required to completely describe the system at any given moment in time $t$. The state is commonly represented as a vector, denoted $\mathbf{x}(t)\in\mathbb{R}^n$.

Beyond the state, other variables also influence the system’s behavior. Some of these variables are **control inputs**, denoted by $\mathbf{u}(t)\in\mathbb{R}^m$, whose values can be manipulated by a user or controller to affect the system. Others are **disturbance inputs**, denoted by $\mathbf{d}(t)\in\mathbb{R}^p$, whose values arise from external sources outside the user’s control—such as unknown environmental forces or random disturbances.

:::{admonition} Example: Motion of an aircraft
:class: example

The state might consist of position, velocity, orientation, and angular rates. The control inputs include deflections of the elevator, rudder, and ailerons, while disturbance inputs could represent wind gusts.
:::

:::{admonition} Example: Population dynamics in a forest
:class: example

The state could include the number of wolves and rabbits; control inputs might correspond to deliberate changes in tree planting or harvesting; disturbance inputs could represent fluctuations due to climate events like floods, droughts, or snowfall.
:::

The value of the system state changes over time. At each instant $t$, the rate of change of the state, $\dot{\mathbf{x}}(t)$, depends on the current state $\mathbf{x}(t)$, control inputs $\mathbf{u}(t)$, and disturbance inputs $\mathbf{d}(t)$. This time evolution of the state can generally be expressed using a *first-order* ordinary differential equation, where the function $f$ encapsulates the **dynamics** of the system:


```{math}
:label: eq-ch1-dynamics

\dot{\mathbf{x}}(t) = f(\mathbf{x}(t), \mathbf{u}(t), \mathbf{d}(t), t).
```

<!-- {eq}`cs_14` -->


Collectively, we refer to the dynamics (i.e., first-order ODE), state, control, and disturbance as a **dynamical system**.

Essentially, we have a first-order ODE. To compute the state at any time in the future given the current (initial) state, we can simply integrate the dynamics.


```{math}
:label: eq-ch1-dynamics-solution
\mathbf{x}(t_f) = \mathbf{x}(t_0)  + \int_{t_0}^{t_f} f(\mathbf{x}(\tau), \mathbf{u}(\tau), \mathbf{d}(\tau), \tau) d\tau
```


```{exercise}
:label: ch1-dynamics
List other examples of dynamical systems.
```

## Taxonomy of Dynamical Systems

We have defined what a dynamical system is and seen that such systems appear in countless fields: chemistry, biology, ecology, finance, engineering, and many more. Let's now narrow our focus to dynamical systems as encountered in aerospace engineering. In this context, we often deal with *physical* systems (such as rigid bodies, structural components, or entire aircraft) whose motion results from forces and moments, and whose behavior is governed by *physics*. Specifically, we are interested in **mechanical dynamical systems**, which are governed by Newton's second law: $\Sigma F = m\ddot{x}$.

::::{admonition} Example: Mass–spring–damper system
:class: example

Consider a mass $m$ that moves horizontally and is connected to a fixed wall by a spring and a damper in parallel. An external force $u(t)$ acts on the mass. This simple model can represent, for example, the motion of a piece of equipment on a vibration-isolating mount.

```{figure} figs/mass-spring-damper-introduction.svg
:name: fig-ch1-mass-spring-damper
:alt: A mass m is connected to a fixed wall by a spring k and damper b in parallel on a frictionless surface. Displacement x(t) is positive to the right from the unforced equilibrium position, and the applied force u(t) is positive to the right.
:width: 100%
:align: center

The mass–spring–damper system. The dashed line marks the equilibrium reference for the mass's left edge; the illustrated displacement is positive.
```

**What do we want to predict?** We care about the mass's **position**, described by its displacement $x(t)$ from the equilibrium position when no external force is applied. We take motion and forces to the right as positive. Our goal is to predict $x(t)$ given the applied force and the initial conditions.

**Identify the forces.** Assume that the mass is constant, the surface is frictionless, and the spring and damper are linear, with constant stiffness $k>0$ and damping coefficient $b\geq 0$. The horizontal forces on the mass are:

- The applied force: $F_{\mathrm{applied}}(t)=u(t)$.
- The spring force: $F_{\mathrm{spring}}(t)=-kx(t)$. The spring opposes displacement from equilibrium.
- The damping force: $F_{\mathrm{damper}}(t)=-b\dot{x}(t)$. The damper opposes the mass's velocity relative to the fixed wall.

The weight and normal force balance vertically, so they do not enter the horizontal equation of motion. The minus signs above encode the force directions: for instance, a positive displacement produces a spring force to the left, while a negative displacement produces a spring force to the right.

**Apply Newton's second law.** The sum of the horizontal forces equals mass times acceleration:

```{math}
:label: eq-ch1-msd-force-balance
m\ddot{x}(t)=u(t)-b\dot{x}(t)-kx(t).
```

Rearranging gives the **equation of motion**:

```{math}
:label: eq-ch1-msd-motion
m\ddot{x}(t)+b\dot{x}(t)+kx(t)=u(t).
```

This is a second-order ordinary differential equation. To predict the motion, we need both the initial position $x(t_0)$ and the initial velocity $\dot{x}(t_0)$, along with the input $u(t)$ for the time interval of interest.

**Connect to the state.** Even though position is the quantity we care about, position alone is not enough to predict the future: two masses at the same position can move in different directions or at different speeds. We therefore choose the two-component state

```{math}
\mathbf{x}(t)=\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}
=\begin{bmatrix}x(t)\\\dot{x}(t)\end{bmatrix}.
```

Here, the scalar $x(t)$ is the displacement, while the bold symbol $\mathbf{x}(t)$ is the state vector. The equation of motion can now be written as two first-order equations:

```{math}
:label: eq-ch1-msd-state
\begin{aligned}
\dot{x}_1(t)&=x_2(t),\\
\dot{x}_2(t)&=-\frac{k}{m}x_1(t)-\frac{b}{m}x_2(t)+\frac{1}{m}u(t).
\end{aligned}
```

The position we want to observe is the **output**, $y(t)=x_1(t)$. This example has a finite-dimensional state, and its dynamics are linear and time-invariant when $m$, $b$, and $k$ are constant—the system types we discuss next.
::::

Even within the realm of mechanical dynamical systems, there exists a wide variety of system types. To better understand these, let’s consider the following taxonomy:

```{figure} figs/dynamical-systems-taxonomy.svg
:name: fig-ch1-dynamical-systems-taxonomy
:alt: Mechanical dynamical systems branch into finite-dimensional and infinite-dimensional systems, then into linear and nonlinear systems, and finally into time-invariant and time-varying systems. All eight combinations are shown. The finite-dimensional, linear, time-invariant branch is highlighted as the course focus.
:width: 100%
:align: center

A taxonomy of mechanical dynamical systems. Each path combines three independent distinctions: state dimension, linearity, and time dependence. The blue path marks the finite-dimensional, linear, time-invariant systems studied in this course.
```

- **Infinite vs. Finite Dimensional:** The dimensionality refers to the size of the state vector describing the system. When only a finite number of variables are required (such as the position and orientation of an aircraft), the system is said to be finite dimensional. In contrast, modeling a fluid flow or a continuous beam theoretically involves an *infinite* number of degrees of freedom (e.g., the positions of all the fluid particles), which leads to partial differential equations since there is a continuum in both time and space. However, in practice, solving PDEs involves discretizing the problem, breaking it into a large but finite number of components, using techniques such as computational fluid dynamics (CFD) or finite element analysis (FEA). In this course, we focus on **finite-dimensional** dynamical systems.

- **Linear vs. Nonlinear:** The system dynamics, described by the function $f$, may be linear or nonlinear in their inputs. *Linear* dynamical systems are particularly attractive because they possess predictable properties, and we can leverage powerful tools from linear algebra to analyze them. *Nonlinear* systems, on the other hand, are generally much more challenging: each nonlinear phenomenon can exhibit unique behavior, and analytical techniques do not typically transfer between different types of nonlinearities. For the purposes of this course, we concentrate on **linear** dynamical systems.

- **Time-Invariant vs. Time-Varying:** Some systems possess dynamics that are constant over time (time-invariant), while others can change as time progresses (time-varying). For example, the traffic flow on a road can change dramatically between rush hour and late at night, illustrating time-varying dynamics. Time-invariant systems are generally easier to analyze and design for. In this course, we are interested in **time-invariant** dynamical systems.

Our focus on **linear time-invariant (LTI) dynamical systems** might at first seem overly restrictive. After all, it is fair to say that no real-world system is truly LTI. So, why dedicate so much attention to these systems? The key reason is that LTI systems are *solvable*. Thanks to linear algebra, we can rigorously model, analyze, and compute with LTI systems.

Moreover, the tools and theory developed for linear systems often work surprisingly well in practice, even when analyzing and controlling nonlinear systems. By taking the first-order Taylor expansion (i.e., *linearizing* a nonlinear system around an operating point), we can apply linear system analysis locally. Iteratively applying this linearization in a *feedback loop* is a core concept in many modern control algorithms.

Similarly, the depth and versatility of linear system theory influences how engineers design structures: by building systems whose properties approximate those of linear systems, we can create engineered systems that are easier to analyze and control.



## Knowledge check

```{exercise} Knowledge check 
- As an engineer, why is it important to have a model of the system you are studying?
- Is a more complex and detailed model always better?
- What does LTI stand for?
- Why should we care about LTI systems even though almost all real-world systems are not LTI?
```




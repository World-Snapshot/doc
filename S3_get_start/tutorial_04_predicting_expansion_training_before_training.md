# Tutorial 4: Predicting Modality-Expansion Training Outcomes Before Training

The same rule extends from four initial tasks to 1,148 trained tasks; the
resulting routes learn the requested relation for individual examples; and a
target becomes substantially easier to learn when it uses a representation
already understood by the frozen generator. Together, these results support
the Unified Law as both a way of organizing visual tasks and a learning
principle. The law explains the large-scale success of WSM, predicts which
representation of a new target will be easier to acquire, and provides a
practical rule for building future task routes.

## Three Complementary Levels of Evidence

This section asks three progressively harder questions. First, did the rule
continue to work after the four tasks that revealed it? Second, did the
resulting routes learn the requested relation for each example? Third, can we
directly test the proposed reason that some representations are easier for a
frozen generator to acquire? The three levels move from breadth, to genuine
input–output correspondence, to a controlled test of the learning mechanism.

| Level | The question | What we did | What it shows |
|---|---|---|---|
| I: broad use | Was the law fitted only to the four tasks that first revealed it? | We established the four interfaces with four initial Tunnels, then kept the shared backbone frozen and trained the other 1,144 task routes. | The same rule realizes 1,148 trained and evaluated tasks, covering 39 output groups and all four interfaces. |
| II: real input–output learning | Did each route learn the requested relation for each example, or only a typical output for its modality? | We keep every prediction fixed and deliberately pair it with the wrong held-out target. A generic output would be equally close before and after this shift. | Correct pairs have 41.4% lower error overall, with a 51.9% median reduction per TunnelingNet. The routes therefore follow the individual input and target. |
| III: why representation matters | Does a frozen generator learn the same information more easily when it is written in a representation the generator already knows? | We write the same surface-normal target in five lossless coordinate systems: its native VAE coordinates and four reversible channel rearrangements. Every version reconstructs exactly the same normal image; only its familiarity to the backbone changes. | Native coordinates lower checkpoint-averaged error by 20.1%–26.6%, produce the lowest final error, and win 59 of 64 final sample–transformation comparisons. |

### Level I: The Rule Extends Far Beyond the Tasks That Revealed It

We first developed TunnelingNets 003, 270, 275, and 313, one representative task for
each of the four interfaces. These four experiments established how a task
should be expressed and where a TunnelingNet should connect to the shared
generator. We then applied that rule to the other 1,144 routes. Each route was
trained and evaluated while the shared generator remained frozen. The result
is 1,148 trained tasks across 39 output groups. This order matters: thousands
of results were obtained after the common rule had already been formed, so the
rule is not a summary invented separately for each finished task.

### Level II: The Routes Learn Each Requested Relation, Not Only the Appearance of a Modality

A model could produce a plausible depth map, normal map, or mask without
following the particular input image. We test this possibility without changing
any prediction. For every TunnelingNet, we first compare each prediction with its true
held-out target. We then shift the targets between examples and compare the
same predictions with targets belonging to other inputs. An output that only
repeats a generic modality pattern receives essentially the same error after
the shift. A prediction that follows its own input loses agreement. Correct
pairing reduces error in every interface, by 41.4% over the whole task graph,
and the median TunnelingNet loses 51.9% of its agreement after targets are shifted.
The thousand-task result therefore reflects sample-specific visual relations.

### Level III: The Same Information Is Easier to Learn When Its Representation Matches the Backbone

The first two levels show that the law works broadly and that the routes learn
real relations. The third level tests why representation choice changes the
difficulty of learning. We use RGB-to-surface-normal estimation and write every
normal target in five different coordinate systems. The first is the native VAE
representation seen by the generator during pretraining. The other four simply
rearrange the 32 VAE channels. Each rearrangement is perfectly reversible: it
removes no information and reconstructs exactly the same normal image after the
inverse rearrangement. It therefore simulates a modality encoded in a complete
but unfamiliar organization.

This comparison separates two ideas that are often confused. A representation
can encode and decode a target perfectly, while a pretrained backbone may still
be unfamiliar with how that representation organizes the information. Here all
five versions are equally complete; only their match to the frozen generator
changes. We keep the task, data, backbone, TunnelingNet, optimization, update
budget, and normal evaluator identical. Thus, any consistent learning advantage
comes from representation–backbone alignment.

Before training the five Tunnels, we ask the frozen backbone to predict each
coordinate system. Its residual is lowest for the native coordinates
(1.249, versus 1.653–1.835), confirming that these are the coordinates
most familiar to the pretrained generator. We then train all five versions and
measure the same native normal-angle error at eight shared checkpoints on 16
held-out examples. The result follows the prediction. Native coordinates have
the lowest checkpoint-averaged error (23.39°, versus
29.28°–31.85°), a 20.1%–26.6% reduction. They also achieve
the lowest final error (15.20°, versus
18.29°–22.89°) and win 59 of 64 final
sample–transformation comparisons.

### Takeaway: The Law Predicts Both What Can Be Unified and How to Make It Learn Efficiently

The three levels establish one connected result. A rule discovered from four
Tunnels extends to 1,148 trained visual tasks. Those routes learn the requested
relation for individual examples across all four interfaces. When the target
information is held exactly constant, the representation already understood by
the frozen generator is learned substantially faster and more accurately.

This gives the Unified Law practical force. Encoding and decoding a modality is
only the first requirement. Efficient modality expansion also places the
target in a representation whose organization is familiar to the shared
backbone. Dense visual targets can often use the backbone's native visual
coordinates directly. Sparse or highly abstract targets benefit from a visual
reorganization or a task-appropriate output boundary. This principle explains
the successful choices observed across the development record and provides a
concrete way to design new Tunnels before paying for full training.

## Mathematical Formalization

### Form I: Generative Unification

The Unified Law has two deliberately separated levels. The law itself is a
representation statement: once the information required by a visual task can
cross the model boundary without losing a task-relevant distinction, the task
can be written as conditional generation of requested world fields from known
world fields. WSM and TunnelingNet provide an empirical realization of this
statement: a shared generator can acquire many such directed relations through
small, independently installed routes. The first level does not depend on a
particular parameterization; the measured parameter counts and training times
belong to the second.

Formally, let $T$ map known fields $C$ to requested fields $Y$ under data
distribution $\mathcal{D}_T$, let $s=(s_C,s_Y)$ be a fixed serialization, and
write $y_a\sim_T y_b$ when two targets are equivalent under the task's native
answer and evaluation. Define the *preservation condition*
$\pi(T,s)\in\{0,1\}$ by

$$
\begin{aligned}
\pi(T,s)=1 \quad\Longleftrightarrow\quad
&s_C(c_a)=s_C(c_b)\\
&\quad\Rightarrow p_T(Y\mid c_a)=p_T(Y\mid c_b),\\
&s_Y(y_a)=s_Y(y_b)\\
&\quad\Rightarrow y_a\sim_T y_b.
\end{aligned}
$$

Thus the condition code preserves every input distinction that can change the
correct answer distribution, and the target code preserves every distinction
that the task evaluates. For a model that observes only this fixed
serialization, $\pi=0$ is an information boundary: no later architecture,
objective, or amount of training can recover a distinction that $s$ has
already erased. A different serialization may restore it; the impossibility
claim is therefore about the declared $s$, not about the task in isolation.

Let $\kappa(T,G,s)\in\{0,1\}$ denote the separate *coverage condition*:
$G$ can consume $s_C(C)$, emit and decode $s_Y(Y)$, and its pretrained target
prior has support for valid structures in that serialized target domain.
Interface compatibility and target knowledge are both required: placing a
field in an independently trained latent space may preserve it perfectly while
still giving the frozen generator no meaning for its coordinates. When
$\pi\kappa=1$, the original task has the generative reduction

$$
\hat z_Y\sim p_{\theta}\!\left(z_Y\mid s_C(C),t\right),
\qquad \hat Y=d_Y(\hat z_Y),
$$

where $t$ is optional text and $d_Y$ is the declared target decoder. Solving
this serialized conditional-generation problem solves $T$ up to $\sim_T$.
This is the formal content of the Unified Law; generation, estimation,
control, reconstruction, and cross-property translation differ in the fields
placed on the two sides of the equation.

![Generative-unification function](S3_get_start/assets/tutorial_04/form_01_generative_unification.svg)

**Form I: generative unification.** Information preservation and backbone
coverage jointly determine whether a task can enter the unified generative
form. In the original binary definition, unified generation occupies the point
$\pi=1,\kappa=1$.

### Form II: Comparative Modality-Expansion Prediction

The known fields $C$, requested fields $Y$, and directed relation
$T:C\rightarrow Y$ describe the task's basic behavior. They do not change
when a model uses autoregression, diffusion, flow matching, or another
prediction mechanism. A backbone $G$ enters through target coverage and the
measured quality and acquisition cost. For another backbone that can consume
the condition and generate the target representation, the same comparison
applies, although its absolute quality, cost, and best route may change.

Let $Q_T(B;G,s)$ be native task quality under acquisition budget $B$, and let
$\mathcal{C}_T(q;G,s)$ be the cost of reaching comparison quality $q$. If
$s^{+}$ preserves more task-relevant information and better matches target
knowledge already present in $G$ than $s^{-}$, the law predicts

$$
\begin{aligned}
Q_T(B;G,s^{+})&\gtrsim Q_T(B;G,s^{-}),\\
\mathcal{C}_T(q;G,s^{+})&\lesssim \mathcal{C}_T(q;G,s^{-}).
\end{aligned}
$$

At fixed budget the aligned design should learn more; at matched quality it
should cost less. The comparison keeps the task, generator, data, and evaluator
fixed, and each task retains its native quality measure. The size of the
advantage varies with target abstraction, information missing from the
condition, and target knowledge already present in the backbone.

![Comparative modality-expansion prediction functions](S3_get_start/assets/tutorial_04/form_02_comparative_prediction.svg)

**Form II: comparative modality-expansion prediction.** Increasing
representation–backbone alignment raises fixed-budget task quality and lowers
the cost required to reach the same target quality.

### Form III: Quantitative Acquisition

The acquisition trajectory can be written as

$$
E_{\mathrm{best}}(B)=E_{\infty}+A(B+B_0)^{-\gamma}.
$$

![Function visualization of modality-expansion training prediction](S3_get_start/assets/tutorial_04/acquisition_prediction.svg)

**Modality-expansion training prediction as a mathematical function.** The
backbone-aligned representation $s^{+}$ reaches a lower error under the same
budget $B^{*}$ and reaches the same target quality $q$ with a smaller
acquisition cost than the less-familiar representation $s^{-}$.

### Representational Accessibility and Operational Mastery

Representational accessibility and operational mastery are different
quantities. For field $X_i$, define accessibility at tolerance $\epsilon_i$ as

$$
A_i(\epsilon_i)=\mathbf{1}\!\left[r_i\leq\epsilon_i\right],
$$

and summarize operational mastery over a declared task set $\mathcal{T}_i$ by
the task-quality profile

$$
\mathbf{M}_i(\mathcal{T}_i)=
\left(Q_T\right)_{T\in\mathcal{T}_i},
$$

where $X_i$ participates as a condition, target, or intermediate field in
one-to-one, one-to-many, many-to-one, or composed conversions. Accessibility is
the first requirement; operational mastery adds measured relations with other
fields. An accurate round trip does not imply high $Q_T$.

This distinction includes the earlier observation that reconstruction and
compatibility are different quantities. The private round-trip error $r_i$ of
a codec can approach zero while the directed cross-field error
$e_{i\rightarrow j}$ remains high; equal dimensions and matched marginal
statistics do not make two latent coordinates synonymous. Compatibility
requires the preservation condition plus a sample-level relation and usable
target semantics.

The abstraction discarded by a codec is measured by
$\alpha(Z;X)=H(X\mid Z)$, while the unresolved information in a directed task
is $\mu(C\rightarrow Y\mid t)=H(Y\mid C,t)$. These quantities explain why the
useful objective changes from continuous reconstruction toward symbolic
prediction as abstraction increases, and why reversing condition and target
creates a different task. Text, noise, another field, or a pretrained prior
must supply choices not determined by the condition.

The result gives the comparative learning prediction a direct experimental
meaning: complete information is necessary, and a representation already
understood by the backbone makes that information substantially easier to
learn. The law therefore provides both a unified description of visual tasks
and a practical rule for selecting their representations. Native visual
coordinates are the first choice for dense visual targets; sparse and abstract
targets call for a visual reorganization or a suitable output boundary.

### Summary of the Three Mathematical Forms

1. **Form I asks whether the task can be unified.** It checks whether the
   representation preserves the information required by the task and whether
   the backbone can use that representation.
2. **Form II tells us which representation to choose before training.** A
   representation that the backbone understands better should learn faster,
   reach higher quality under the same budget, and require less training to
   reach the same quality.
3. **Form III predicts how much modality-expansion training is needed.** Its
   curve estimates the quality reached at a given budget, the budget needed for
   a target quality, and where further training begins to saturate.

### In Plain Language

Whenever we want to generate a new modality, we first need to drive a solid
stake into the ground. Around that stake, we can quickly build many related
generative abilities, just as a video backbone supports many video tasks. If
the new target is fundamentally different, such as audio or action, we may
have to train a new backbone—a new large stake. In the region between two such
backbones, however, a few smaller stakes may be enough to make the route
passable. It is like a suspension bridge: one strong anchor stands on each
side, while a lighter structure creates the path between them. It is also like
a building supported by major columns, with smaller supports filling the space
between them. Modality-expansion training studies how to place and train these
smaller stakes. Scaling laws study how to train a large stake to become larger
and stronger; we study how far an existing large stake can extend its
capabilities, how to use that reach, and where its boundary finally forces us
to build another large stake.

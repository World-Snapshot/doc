# Tutorial 2: Visual Emergence and Visual Chains of Thought

The following examples show that: **1.** in some cases, the model's prediction
follows the input condition more faithfully than the paired ground-truth image
does; **2.** a model can imagine missing 3D structure from 2D clues; **3.** it
can translate between unfamiliar forms of world information; **4.** it can use
its prior to complete missing details; **5.** it can combine evidence across
time; **6.** it can infer physical properties that cannot be seen directly;
**7.** it can fail much like a human when the available evidence is
insufficient; and **8.** these emerging forms of visual intelligence can
become the steps of self-contained visual chains.

### Depth-Controlled Human Generation

![Task 000116: relative depth and text to RGB](S3_get_start/assets/tutorial_02/Task_000116.webp)

**Task 000116 · Relative Depth + Text $\rightarrow$ RGB.** This first example
is clearly neither a visual chain of thought nor an emergent effect. It is,
however, a very strong example of depth-controlled human generation. I
deliberately selected a ground-truth image that is slightly misaligned with the
depth condition. We can see that the prediction is actually more faithful to
the condition, and in that sense more correct, than the ground truth.

### Normal-Controlled Human Generation

![Task 000270: surface normals and text to RGB](S3_get_start/assets/tutorial_02/Task_000270.webp)

**Task 000270 · Surface Normals + Text $\rightarrow$ RGB.** Here, surface
normals control the generation of a person. This may be considered a new task,
or at least a comparatively rare form of pose-guided video generation. It can
also be understood as a form of rendering. I am already looking forward to
seeing how this kind of capability can be applied in the real world.

### When a Generated Subject Looks Better Than the Ground Truth

![Task 001194: relative weight and text to RGB](S3_get_start/assets/tutorial_02/Task_001194.webp)

**Task 001194 · Relative Weight + Text $\rightarrow$ RGB.**

![Task 001271: support-surface area and text to RGB](S3_get_start/assets/tutorial_02/Task_001271.webp)

**Task 001271 · Support-Surface Area + Text $\rightarrow$ RGB.** Sometimes,
the subject generated from a world-information condition can look even better
than the ground truth. It is difficult not to marvel at the charm of visual
intelligence.

### When the Visual Evidence Is Insufficient

![Task 001964: ambient-light color and text to RGB](S3_get_start/assets/tutorial_02/Task_001964.webp)

**Task 001964 · Ambient-Light Color + Text $\rightarrow$ RGB.** Sometimes the
prediction is not especially accurate because the available visual information
is insufficient, or because two kinds of world information are only weakly
related. This is actually very similar to the human brain. When our own visual
input or evidence is insufficient, we also struggle to produce the result we
want.

### Converting Between Two Forms of Depth

![Task 000195: absolute depth to relative depth](S3_get_start/assets/tutorial_02/Task_000195.webp)

**Task 000195 · Absolute Depth $\rightarrow$ Relative Depth.** Two forms of
depth information can be converted into one another. This is a very elegant
image.

### Inferring Depth from Another World Modality

![Task 000272: surface normals to relative depth](S3_get_start/assets/tutorial_02/Task_000272.webp)

**Task 000272 · Surface Normals $\rightarrow$ Relative Depth.** When we see a
human body, we can infer its depth regardless of which modality is carrying the
observation. There is nothing problematic about this: this is how humans think,
and therefore a model should be able to think this way too.

### Recognizing a Cat and Inferring Its Depth from Curvature

![Task 000349: curvature to relative depth](S3_get_start/assets/tutorial_02/Task_000349.webp)

**Task 000349 · Curvature $\rightarrow$ Relative Depth.** From the curvature
pattern alone, the model infers that the subject is a cat and produces the
cat's depth map. This is clearly a new visual task—an astonishing demonstration
of its power!

### Imagining 3D Structure from 2D Cues

![Task 000426: edges to relative depth](S3_get_start/assets/tutorial_02/Task_000426.webp)

**Task 000426 · Edge $\rightarrow$ Relative Depth.**

![Task 000618: DWPose and RGB to relative depth](S3_get_start/assets/tutorial_02/Task_000618.webp)

**Task 000618 · DWPose + RGB $\rightarrow$ Relative Depth.** As humans, even
from simple depth cues or a two-dimensional comic drawing, we can mentally
reconstruct a sense of three-dimensional space. A model should clearly be able
to do something similar. It can infer 3D space from a 2D line drawing; mentally
completing the shape and depth of a human body from sparse pose cues follows the
same principle.

### Beautiful Normals and an Adorable Puppy

![Task 000273: surface normals to absolute depth](S3_get_start/assets/tutorial_02/Task_000273.webp)

**Task 000273 · Surface Normals $\rightarrow$ Absolute Depth.**

![Task 000311: surface normals and RGB to absolute depth](S3_get_start/assets/tutorial_02/Task_000311.webp)

**Task 000311 · Surface Normals + RGB $\rightarrow$ Absolute Depth.** Beautiful
surface normals—and an adorable puppy.

### The Prior Has Already Created Visual Intelligence

![Task 000465: edges and RGB to absolute depth](S3_get_start/assets/tutorial_02/Task_000465.webp)

**Task 000465 · Edge + RGB $\rightarrow$ Absolute Depth.** The prior has truly
already created visual intelligence. We simply need to make fuller use of this
capability.

### What Humans Cannot Infer, Models Cannot Infer Either

![Task 000157: relative depth and RGB to surface normals](S3_get_start/assets/tutorial_02/Task_000157.webp)

**Task 000157 · Relative Depth + RGB $\rightarrow$ Surface Normals.**

![Task 000196: absolute depth to surface normals](S3_get_start/assets/tutorial_02/Task_000196.webp)

**Task 000196 · Absolute Depth $\rightarrow$ Surface Normals.** Visual
information that humans cannot reliably infer cannot be reliably inferred by a
model either.

### Two Kinds of Evidence Can Complement Each Other

![Task 000850: human segmentation and RGB to absolute depth](S3_get_start/assets/tutorial_02/Task_000850.webp)

**Task 000850 · Human Segmentation + RGB $\rightarrow$ Absolute Depth.** Two
kinds of information can complement each other. The model considers both at
the same time and achieves a result beyond what either input could predict on
its own.

### Understanding the Convention of Surface Normals

![Task 000428: edges to surface normals](S3_get_start/assets/tutorial_02/Task_000428.webp)

**Task 000428 · Edge $\rightarrow$ Surface Normals.** Surface normals can be
regarded as a kind of convention. Once the model understands it, the model
knows that predicting this space entails fixed behavioral rules. For example,
upward-facing surfaces have values whose distribution is more strongly biased
toward green. When this convention is internalized through the model's own way
of understanding, it also helps explain why we can train the task successfully
and much faster.

### Recovering Details from Two Inputs Across Time

![Task 000313: surface normals and RGB to edges](S3_get_start/assets/tutorial_02/Task_000313.webp)

**Task 000313 · Surface Normals + RGB $\rightarrow$ Edge.** The advantage of
two inputs over a single input is also reflected in the model's ability to
mentally complete and add details of the people in the scene. Here, the RGB
image does not correspond one-to-one with the normal map because the people's
poses have already changed. In this situation, the line drawing cannot be
predicted from the normals alone. By using the appearance of the same people at
another moment, however, the model can reconstruct those details and produce a
better prediction. These details have indeed been retained in the model's
learned knowledge.

### Converting Between 3D and 2D Human Pose

![Task 000778: MediaPipe Pose and RGB to DWPose](S3_get_start/assets/tutorial_02/Task_000778.webp)

**Task 000778 · MediaPipe Pose + RGB $\rightarrow$ DWPose.** This task converts
between 3D and 2D representations of the human body. An astonishing new visual
task!

### Estimating Weight from Object Category

![Task 000901: object category to relative weight](S3_get_start/assets/tutorial_02/Task_000901.webp)

**Task 000901 · Object Category $\rightarrow$ Relative Weight.** Different
object categories naturally tend to have different relative weights. If we
first predict an object's category, we can then use recognition to estimate the
weight of an object in a video. This is visual weight estimation—a
comparatively rare visual task, but one that may become extremely useful in the
future. Many kinds of material-related capabilities can be built around it. It
was previously difficult to realize, but it may become widely used in the
future.

### Estimating Weight from Volume, Shape, and Appearance

![Task 001093: solid volume and RGB to relative weight](S3_get_start/assets/tutorial_02/Task_001093.webp)

**Task 001093 · Solid Volume + RGB $\rightarrow$ Relative Weight.** In general,
the larger an object's volume is, the heavier it is, although its density must
also be considered. We can use its shape and appearance to infer a plausible
density, and then predict a reasonably credible weight.

### Understanding Friction from Appearance and World Information

![Task 000017: RGB to relative static-friction force](S3_get_start/assets/tutorial_02/Task_000017.webp)

**Task 000017 · RGB $\rightarrow$ Relative Static-Friction Force.** The
friction of an object is surprisingly easy to recognize, whether the clue is
its name, what it looks like in RGB, or our sense of its relative density. This
is also why images that encode world information at scale are so important:
they allow us to understand and perceive the world in much greater detail.

### Inferring Material Class from Material Regions

![Task 001906: material regions to material class](S3_get_start/assets/tutorial_02/Task_001906.webp)

**Task 001906 · Material Regions $\rightarrow$ Material Class.** In most
cases, we can infer the material class from texture and material cues, although
humans generally depend more strongly on shape.

### Illumination Helps Us Recognize Material Class

![Task 002021: ambient-light color and RGB to material class](S3_get_start/assets/tutorial_02/Task_002021.webp)

**Task 002021 · Ambient-Light Color + RGB $\rightarrow$ Material Class.** By
combining the color of the ambient light with the object's own color, we can
infer its material class. When everything is dark, we may be unable to tell
what kind of surface we are seeing. Once the object is sufficiently
illuminated, however, a human can make a much more informed judgment. The
darker the illumination, the lower the chance of a reliable inference; the
brighter it is, the easier the material becomes to recognize. Overall, the
World Snapshot Model is learning to perceive the world in a way that closely
resembles human cognition.

### Density Estimation from RGB

![Task 000020: RGB to density](S3_get_start/assets/tutorial_02/Task_000020.webp)

**Task 000020 · RGB $\rightarrow$ Density.** Predicting density information
from RGB is a very rare but very important density-estimation task. We created
this task. To the best of my recollection, the small number of related papers
already date back six or seven years.

### Inferring Diffuse Reflectance from RGB

![Task 000026: RGB to diffuse reflectance color](S3_get_start/assets/tutorial_02/Task_000026.webp)

**Task 000026 · RGB $\rightarrow$ Diffuse Reflectance Color.** In some cases,
it is entirely reasonable to estimate directly from an object's RGB appearance
how strongly it reflects light and what color that reflected light will be. Our
model can do exactly this. This gives our method genuine potential as a path
toward a super visual model.

### Rerendering, Inverse Rendering, and Material Creation

![Task 000031: RGB to base color](S3_get_start/assets/tutorial_02/Task_000031.webp)

**Task 000031 · RGB $\rightarrow$ Base Color / Albedo.**

![Task 000301: surface normals to base color](S3_get_start/assets/tutorial_02/Task_000301.webp)

**Task 000301 · Surface Normals $\rightarrow$ Base Color / Albedo.**

![Task 000339: surface normals and RGB to base color](S3_get_start/assets/tutorial_02/Task_000339.webp)

**Task 000339 · Surface Normals + RGB $\rightarrow$ Base Color / Albedo.**

![Task 002650: height and RGB to base color](S3_get_start/assets/tutorial_02/Task_002650.webp)

**Task 002650 · Height + RGB $\rightarrow$ Base Color / Albedo.** Rerendering,
inverse rendering, and the creation of many different kinds of materials are
all fundamental topics. Their importance needs no further explanation.

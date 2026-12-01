---
title: Real-Time Physics-Based IK for Motion Retargeting with Prop Interactions

authors:
  - zz
  - MarkWinter
  - KiaranRitchie
  - TomWaterson
  - Kai
  - Joey

# Publication type: 1 = Conference paper
publication_types:
  - "1"
# Conference start date; replace with official publication date if desired.
date: 2026-12-01T00:00:00.000Z
doi: 10.1145/3829340.3842201

publication: In *SIGGRAPH Asia 2026 Conference Papers*
publication_short: In *SIGGRAPH Asia 2026*

summary: We propose a real-time physics-based IK framework for motion retargeting that preserves spatial semantics and resolves collisions and complex prop interactions across characters.

abstract: >-
  Retargeting animation to new characters is essential for efficient workflows in visual effects and gaming applications. This process is challenging when there are large variations in source and target character scales and body types. Props (particularly those that are animated) further complicate this process. In this work, we propose a novel framework for physically-based animation retargeting from a source character to a target character. Our physical simulation approach integrates inverse kinematics, motion semantics, and collision avoidance to transfer animations between characters with significant differences in body proportions. The key novelty in this is our constraint definition framework for transferring relative distance information in the source animations to the target character. This is designed to generalize the semantic meaning of local distance data across variations in local and global body scale. Our approach is specifically designed to automatically resolve prop interactions during retargeting (including with animated props). We demonstrate the effectiveness of our method in a number of representative retargeting examples and show compelling comparisons with the state-of-the-art.

tags:
  - motion retargeting
  - inverse kinematics
  - character animation
  - physics-based simulation
  - prop retargeting

draft: false
featured: false

# Uncomment and update when supplementary material is available.
links:
- name: Supplements
  url: physical-ik-retargeting-with-props-supplement.pdf

url_pdf: 'physical-ik-retargeting-with-props.pdf'
url_code: ''
url_dataset: ''
url_poster: ''
url_project: ''
url_slides: ''
url_source: ''
url_video: 'https://www.bilibili.com/video/BV13cyCzqERj'

# Add the corresponding image to this publication folder.
image:
  filename: physical-ik-retargeting-with-props.png
  focal_point: Smart
  preview_only: false

projects: []
slides: ""
---

## Overview

<!-- Uncomment if the teaser is not already displayed by Wowchemy:
![Retargeting across characters with different body proportions](physical-ik-retargeting-with-props.png)
-->

[Paper](physical-ik-retargeting-with-props.pdf) · [Supplemental Material](physical-ik-retargeting-with-props-supplement.pdf) · [ACM Digital Library](https://doi.org/10.1145/3829340.3842201) · [BibTeX](#bibtex)


Motion retargeting becomes particularly challenging when source
and target characters have substantially different body proportions,
especially when animations involve interactions with props.

We introduce a real-time physics-based inverse kinematics framework
that addresses these challenges through:

- **Spatial semantic preservation:** Transfer meaningful spatial
  relationships between body parts across characters with different
  proportions.
- **Physics-based collision avoidance:** Resolve body and environmental
  collisions during motion retargeting.
- **Prop-aware retargeting:** Automatically adapt animated props,
  including their positions and scales, to preserve character–prop
  interactions.
- **Real-time performance:** Achieve an average retargeting time
  of 1.08 ms per frame in Unreal Engine 5.

## Video

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden;">
  <iframe
    src="https://player.bilibili.com/player.html?bvid=BV13cyCzqERj&page=1&autoplay=0"
    style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0;"
    allowfullscreen="true"
    scrolling="no"
    frameborder="0">
  </iframe>
</div>

## Retargeting Results

Our framework retargets animations across characters with
substantially different body proportions while preserving
spatial relationships and resolving collisions.

The following examples demonstrate retargeting across a variety
of character motions and prop interactions, including object
manipulation, riding, and interactions with static and animated props.

<style>
.wide-video-gallery {
    width: 100%;
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin: 20px 0 30px;
}

.wide-video-gallery video {
    width: 100%;
    height: auto;
    display: block;
    background: white;
}

@media (max-width: 768px) {
    .wide-video-gallery {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 8px;
    }
}
</style>

<div class="wide-video-gallery">


  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_1.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_2.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_3.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_4.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_5.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_6.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_7.mp4" type="video/mp4">
    </video>
  </div>

  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/output_8.mp4" type="video/mp4">
    </video>
  </div>
</div>

## Method

Our framework consists of three stages: initial inverse kinematics,
physics-based inverse kinematics, and prop-aware post-processing.

### 1. Initial Inverse Kinematics

We first generate an initial target pose using scale-adjusted
hand and foot targets. This provides an initialization for the
subsequent physics-based optimization.

### 2. Physics-Based Inverse Kinematics

We represent the character using articulated rigid bodies and
formulate motion retargeting as a constraint-based optimization
problem. Our framework integrates articulation, pose tracking,
collision avoidance, and spatial semantic constraints.

#### Spatial Semantic Constraints

To preserve meaningful spatial relationships across characters
with different body proportions, we transfer closest-point
relationships between body parts from the source animation
to the target character.

Affine mappings between corresponding collision proxies allow
these relationships to adapt to differences in both local
and global body dimensions.

<figure style="width:90%; margin:24px auto;">
  <div style="display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:6%; align-items:center;">
    <img src="physical-ik-retargeting-with-props.png"
         style="width:100%; height:auto;">
    <img src="images/rigidbody_setup_and_ik_constraint.svg"
         style="width:100%; height:auto;">
    <img src="images/relative_ik_constraint.svg"
         style="width:100%; height:auto;">
  </div>
  <figcaption style="text-align:center; margin-top:16px;">
    Rigid body representation and spatial semantic constraint formulation.
  </figcaption>
</figure>

#### XPBD Solver

We solve the resulting constraints using extended position-based
dynamics (XPBD). At each time step, the solver processes collisions,
integrates rigid body positions and orientations, iteratively
projects constraints, and updates velocities.

<img src="images/xpbd_algorithm.svg"
     style="width:60%; height:auto; display:block; margin-left:0; margin-right:auto;"
     alt="XPBD Time Step">

### 3. Prop-Aware Post-Processing

Retargeting character motion alone may not preserve interactions
with props, particularly when source and target characters have
substantially different body proportions.

Our prop-aware optimization adjusts hand positions, prop attachment
positions, and prop scales to preserve character–prop relationships,
followed by collision resolution to reduce penetration.

<img src="images/prop_demo.png" style="width:80%; height:auto;">

The framework supports both static and animated props, as well as
interactions involving multiple props.

## Quantitative Evaluation

We evaluate our framework against forward kinematics (FK),
MeshRet, and sphere-based retargeting, along with different
stages of our own pipeline.

| Method | MSE ↓ | Local MSE ↓ | Penetration (%) ↓ | Contact error ↓ | ms/frame ↓ |
|---|---:|---:|---:|---:|---:|
| FK (copy) | **0.106** | **0.0062** | 0.184 | 2.173 | **0.035** |
| MeshRet | 0.135 | 0.01097 | 0.130 | 3.010 | 60.405 |
| Sphere | 0.123 | 0.0073 | 0.385 | 2.954 | 0.107 |
| IK (ours) | 0.122 | 0.0132 | 0.139 | 1.977 | 0.089 |
| PIK (ours) | 0.129 | 0.0090 | **0.031** | 1.452 | 0.915 |
| PIK with props (ours) | 0.118 | 0.0077 | 0.032 | **1.190** | 1.080 |

Our physics-based IK significantly reduces penetration compared
with the baseline methods. Incorporating prop-aware optimization
further improves contact preservation, achieving the lowest
contact error among all evaluated methods.

The complete framework runs at an average of 1.08 ms per frame
in Unreal Engine 5, demonstrating its suitability for real-time
animation applications.

## Ablation Studies

### PIK Pipeline Ablation

We evaluate the contribution of each stage of our retargeting
pipeline: initial inverse kinematics (IK), physics-based IK
with spatial semantic constraints, and prop-aware post-processing.

Interestingly, prop post-processing alone improves contact
preservation and reduces interpenetration at a relatively low
computational cost. Combining it with the XPBD solver further
improves contact preservation while maintaining real-time performance.

<figure style="width:80%; margin:24px auto;">
  <img src="images/pipeline_ablation.png"
       style="width:100%; height:auto;">
   <figcaption style="text-align:center;">
    Qualitative comparison of (IK) initial inverse kinematics,
    (a) IK with XPBD,
    (b) IK with prop post-processing, and
    (c) the full retargeting pipeline.
  </figcaption>
</figure>

| Method | MSE ↓ | Local MSE ↓ | Penetration (%) ↓ | Contact error ↓ | ms/frame ↓ |
|---|---:|---:|---:|---:|---:|
| IK | 0.122 | 0.0132 | 0.139 | 1.977 | **0.089** |
| IK + XPBD | 0.129 | 0.0090 | **0.031** | 1.452 | 0.915 |
| IK + Prop | **0.106** | **0.0075** | 0.040 | 1.304 | 0.298 |
| Full Pipeline | 0.118 | 0.0077 | 0.032 | **1.190** | 1.080 |

## Limitations and Future Work

Our method can struggle with composite props whose components
require different spatial constraints. In the example below,
the coffee machine and cup are represented as a single animated
prop. Optimizing the cup interaction introduces unwanted motion
of the otherwise stationary coffee machine. Prop damping reduces,
but does not completely eliminate, this motion.

<figure style="width:80%; margin:24px auto;">
  <video autoplay loop muted playsinline
         style="width:100%; height:auto; display:block;">
    <source src="videos/output_Failure.mp4" type="video/mp4">
  </video>
</figure>

Future work includes automatic prop decomposition, multi-character
retargeting, and more complex character–prop interactions.

## BibTeX

{{< bibtex >}}
---
title: Flexible Motion Generation from Language and Style References

authors:
  - Kai
  - BodieCriswell
  - BrianaFedkiw
  - zz
  - Joey
  - DanielHolden

# Publication type.
# Legend: 0 = Uncategorized; 1 = Conference paper; 2 = Journal article;
# 3 = Preprint / Working Paper; 4 = Report; 5 = Book; 6 = Book section;
# 7 = Thesis; 8 = Patent
publication_types:
  - "1"

# arXiv submission date; replace with proceedings publication date if desired.
date: 2026-09-07T00:00:00.000Z
doi: 10.2312/pg.20261038

publication: In *Pacific Graphics 2026 - Conference Papers and Posters*
publication_short: In *Pacific Graphics 2026*

summary: We introduce FlexMoGen, a framework for generating stylized human motion from text prompts and reference clips, supporting long sequences with time-varying styles.

abstract: "FlexMoGen combines language-based control of human motion with example clips that specify stylistic details such as rhythm, articulation, and expressive movement. The framework uses a variational style encoder learned without explicit style labels and a text-conditioned latent diffusion model, connected through a lightweight style adaptation module. Relative positional encoding and training on stylized and non-stylized motion enable long sequences, changing styles, and generalization to previously unseen combinations of text and style. Experiments demonstrate a favorable balance between adherence to the requested action and reproduction of reference style."

tags:
  - motion generation
  - character animation
  - motion style transfer
  - diffusion models
  - deep learning

draft: false
featured: false

links:
  - name: arXiv
    url: https://arxiv.org/abs/2609.08032

url_pdf: ''
url_code: ''
url_dataset: ''
url_poster: ''
url_project: 'https://www.weixianlan.com/papers/flexmogen/'
url_slides: ''
url_source: ''
url_video: 'https://www.youtube.com/watch?v=S4ES4pLayXE'

image:
  filename: flexmogen.png
  focal_point: Smart
  preview_only: false

projects: []
slides: ""
---

## BibTeX

{{< bibtex >}}
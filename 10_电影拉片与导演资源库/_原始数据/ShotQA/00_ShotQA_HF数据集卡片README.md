---
license: cc-by-nc-nd-4.0

extra_gated_prompt: |
  This dataset is released **for non-commercial research only**.
  Please complete the form below; incomplete requests will be rejected.

extra_gated_fields:
  Full name: text
  Affiliation / organisation: text
  Email: text
  Intended use:
    type: select
    options:
      - Research
      - Education
      - Other
  I have read and agree to the terms: checkbox

extra_gated_button_content: "Submit & request access"

configs:
- config_name: default
  data_files:
  - split: sft
    path: sft.json
  - split: grpo
    path: grpo.json
---

# ShotBench: Expert-Level Cinematic Understanding in Vision-Language Models

This is the official dataset of **ShotQA**, the first large-scale training dataset designed for comprehensive cinematography understanding. It contains approximately 70k QA pairs, each consisting of an image or video clip, a cinematography-related question, and four multiple-choice options with one correct answer.

- **Paper:** [ShotBench: Expert-Level Cinematic Understanding in Vision-Language Models](https://arxiv.org/abs/2506.21356)
- **Project Page:** [https://vchitect.github.io/ShotBench-project/](https://vchitect.github.io/ShotBench-project/)
- **Code:** [https://github.com/Vchitect/ShotBench](https://github.com/Vchitect/ShotBench)

## Overview

We introduce **ShotBench**, a comprehensive benchmark for evaluating VLMs’ understanding of cinematic language. It comprises over 3.5 k expert-annotated QA pairs derived from images and video clips of over 200 critically acclaimed films (predominantly Oscar-nominated), covering eight distinct cinematography dimensions. This provides a rigorous new standard for assessing fine-grained visual comprehension in film.

We conducted an extensive evaluation of 24 leading VLMs, including prominent open-source and proprietary models, on ShotBench. Our results reveal a critical performance gap: even the most capable model, GPT-4o, achieves less than 60 % average accuracy. This systematically quantifies the current limitations of VLMs in genuine cinematographic comprehension.

To address the identified limitations and facilitate future research, we constructed **ShotQA**, the first large-scale multimodal dataset for cinematography understanding, containing approximately 70 k high-quality QA pairs. Leveraging ShotQA, we developed **ShotVL**, a novel VLM trained using Supervised Fine-Tuning (SFT) and Group Relative Policy Optimization (GRPO). ShotVL significantly surpasses all tested open-source and proprietary models, establishing a new **state-of-the-art** on ShotBench.

## Citation

If you find ShotBench useful for your research, please cite the following paper:

```bibtex
@misc{
      liu2025shotbench,
      title={ShotBench: Expert-Level Cinematic Understanding in Vision-Language Models}, 
      author={Hongbo Liu and Jingwen He and Yi Jin and Dian Zheng and Yuhao Dong and Fan Zhang and Ziqi Huang and Yinan He and Yangguang Li and Weichao Chen and Yu Qiao and Wanli Ouyang and Shengjie Zhao and Ziwei Liu},
      year={2025},
      eprint={2506.21356},
      achivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2506.21356}, 
    }
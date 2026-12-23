<p align="center">
  <a href="https://github.com/AksaNexus77">
    <img src="https://avatars.githubusercontent.com/u/174234989?v=4&amp;s=320" width="160" height="160" alt="Akbar Ali" />
  </a>
</p>

<h1 align="center">Akbar Ali</h1>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Inter&amp;weight=600&amp;size=24&amp;duration=4200&amp;pause=1400&amp;color=58A6FF&amp;center=true&amp;vCenter=true&amp;width=620&amp;height=52&amp;lines=BS%20Artificial%20Intelligence%20Student%3BAspiring%20AI%2FML%20Engineer%3BExploring%20Large%20Language%20Models%3BBuilding%20Intelligent%20Systems" />
    <img src="https://readme-typing-svg.demolab.com?font=Inter&amp;weight=600&amp;size=24&amp;duration=4200&amp;pause=1400&amp;color=0969DA&amp;center=true&amp;vCenter=true&amp;width=620&amp;height=52&amp;lines=BS%20Artificial%20Intelligence%20Student%3BAspiring%20AI%2FML%20Engineer%3BExploring%20Large%20Language%20Models%3BBuilding%20Intelligent%20Systems" alt="BS Artificial Intelligence Student · Aspiring AI/ML Engineer · Exploring Large Language Models · Building Intelligent Systems" />
  </picture>
</p>

<p align="center">
  Abdul Wali Khan University Mardan (AWKUM) · Expected Graduation 2027<br />
  <em>Learning to build practical AI systems — from machine learning models and LLM fundamentals to hardware-connected digital twins.</em>
</p>

<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Abstract AI banner with a neural network of connected nodes and flowing signal pulses" />
</p>

## About Me

I'm an Artificial Intelligence undergraduate at **Abdul Wali Khan University Mardan (AWKUM)**, expected to graduate in **2027**. I'm drawn to the practical side of AI: turning machine learning ideas into working systems, testing what holds up, and understanding why it works.

I learn best by building. So far that has meant a room-cooling digital twin that connects Arduino hardware, a Python API, and a Unity visualization; an occupancy-prediction workflow with scikit-learn and Streamlit; and from-scratch implementations of n-gram language models and word embeddings. Alongside my studies, I'm part of IEEE AWKUM Student Branch, Afrium, and DAISC Pakistan, where I learn alongside other students in technical communities.

## Current Focus

| Area | What I'm exploring |
| --- | --- |
| **Artificial Intelligence & Machine Learning** | End-to-end workflows: data generation, exploratory analysis, model training, evaluation, and a usable Streamlit interface. |
| **Large Language Models** | The fundamentals from scratch — n-gram language models, text generation, cosine similarity, and Word2Vec-style embeddings. |
| **Neural Networks & Deep Learning** | Model implementation and training practice with PyTorch and LSTM notebooks. |
| **Python Programming** | Writing self-contained implementations and scripts for data workflows, APIs, and language-model fundamentals. |
| **Practical AI Applications** | Connecting models to interfaces and hardware: Flask APIs, Streamlit dashboards, Arduino sensors, and Unity visualization. |

## Featured Projects

### S2Cool Digital Twin

An end-to-end **room-cooling digital twin** that links an Arduino Uno, a Python Flask bridge, and a Unity 6 visualization. Two DS18B20 sensors stream temperature readings into a REST API that computes comfort status and fan recommendations, and fan commands travel back to a 4-wire PWM fan and an L298N-driven heater with a 40 °C safety cutoff.

- **Hardware & firmware:** dual-sensor averaging every two seconds, PWM fan speeds (`OFF`, `LOW`, `MEDIUM`, `HIGH`), and automatic heater control with a 40 °C safety cutoff.
- **Backend:** Flask REST API (`/data`, `/updateFan`) with a background serial bridge and a hardware-free simulator mode for development without the board.
- **Visualization & docs:** Unity 6 room scene with twin fans, live readings overlay, and fan-speed controls, plus wiring and API references.

`Python` · `Flask` · `pyserial` · `Arduino (C++)` · `Unity 6` · `REST API`

*Team lead on the project.* **[View repository →](https://github.com/AksaNexus77/S2Cool_Digital_Twin)**

### Smart Campus Resource Optimizer

An AI-powered **library occupancy predictor** built with Python, scikit-learn, and Streamlit. Given a date and hour, a Random Forest regressor estimates how many people will be in the campus library, and the app turns that prediction into a 24-hour forecast, a weekly planner heatmap, an exam-vs-normal comparison, and study-time recommendations.

- **Pipeline:** synthetic dataset generation (8,784 hourly rows), EDA, feature engineering, model training, and a five-tab Streamlit app with interactive Altair charts.
- **Evaluation:** random 80/20 split, chronological hold-out, and 5-fold expanding-window time-series cross-validation, with lineage metadata stored alongside the model.
- **Engineering quality:** 30 unit tests, 34 integration checks, and a GitHub Actions CI matrix covering Python 3.11–3.13.

`Python` · `scikit-learn` · `pandas` · `NumPy` · `Streamlit` · `Altair`

*Built for the KPIT Python & Data Science Course; trained and evaluated on synthetic data.* **[View repository →](https://github.com/AksaNexus77/smart-campus-resource-optimizer)**

### LLM Training

A learning-by-building repository that implements **the foundations of large language models from scratch** in Python. Each script is self-contained and focuses on one concept with small, illustrative examples.

- **N-gram language models:** bigram, trigram, and higher-order n-gram count and probability models, with text generation by weighted sampling.
- **Embeddings & similarity:** Word2Vec-style training with negative sampling in NumPy (30-dimensional vectors, 80 epochs), cosine similarity, and most-similar-word lookup; the final script also compares against pre-trained GloVe vectors via Gensim.
- **Vectorized scoring:** NumPy matrix multiplication versus explicit loops for large vocabulary similarity search.

`Python` · `NumPy` · `Word2Vec` · `N-grams` · `Gensim`

**[View repository →](https://github.com/AksaNexus77/LLM_Training)**

## Technical Skills

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,cpp,html,css,js,sklearn,pytorch,flask,arduino,unity,git,github&amp;theme=dark" />
    <img src="https://skillicons.dev/icons?i=py,cpp,html,css,js,sklearn,pytorch,flask,arduino,unity,git,github&amp;theme=light" alt="Python, C++, HTML, CSS, JavaScript, scikit-learn, PyTorch, Flask, Arduino, Unity, Git, GitHub" />
  </picture>
</p>

I'm early in my engineering journey, so this reflects where each skill is actually used rather than a proficiency score.

| Level | Technologies |
| --- | --- |
| **Applied in projects** | Python · scikit-learn · pandas · NumPy · Flask · Streamlit · Altair · Matplotlib · Seaborn · Jupyter Notebook · Gensim · C++ (Arduino firmware) |
| **Familiar** | C++ · HTML · CSS · JavaScript |
| **Learning** | PyTorch · CNNs · LSTMs |
| **Tools & workflow** | Git · GitHub · GitHub Actions · VS Code · Arduino IDE · Unity 6 |

## Leadership & Organizations

Alongside my studies, I'm involved with student and technical communities:

| Organization | Role |
| --- | --- |
| [IEEE AWKUM Student Branch](https://www.linkedin.com/company/ieeeawkum/) | Founding Director · General Secretary |
| [Afrium](https://www.afrium.agency/) | Founding Campus Ambassador |
| [DAISC Pakistan](https://www.linkedin.com/company/daisc-pk-dream-ai-student-community/) | Campus Ambassador |

## Education

| Institution | Degree | Expected Graduation |
| --- | --- | --- |
| Abdul Wali Khan University Mardan (AWKUM) | Bachelor of Science in Artificial Intelligence | 2027 |

## Certifications

| Certification | Provider | Completed |
| --- | --- | --- |
| Introduction to Artificial Intelligence | IBM · Coursera | January 2025 |
| Generative AI for Customer Support | IBM · Coursera | January 2025 |
| Google AI Essentials | Google · Coursera | January 2025 |

## GitHub Statistics

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=AksaNexus77&amp;show_icons=true&amp;hide_border=true&amp;theme=github_dark&amp;rank_icon=github&amp;hide=contribs,issues" />
    <img src="https://github-readme-stats.vercel.app/api?username=AksaNexus77&amp;show_icons=true&amp;hide_border=true&amp;theme=default&amp;rank_icon=github&amp;hide=contribs,issues" height="165" alt="Akbar Ali's GitHub statistics" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=AksaNexus77&amp;layout=compact&amp;hide_border=true&amp;theme=github_dark&amp;langs_count=6" />
    <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=AksaNexus77&amp;layout=compact&amp;hide_border=true&amp;theme=default&amp;langs_count=6" height="165" alt="Most used languages across public repositories" />
  </picture>
</p>

## Contribution Activity

<p align="center">
  <a href="https://github.com/AksaNexus77">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=AksaNexus77&amp;bg_color=0d1117&amp;color=8b949e&amp;title_color=e6edf3&amp;line=58a6ff&amp;point=58a6ff&amp;area=true&amp;area_color=58a6ff&amp;grid=true&amp;hide_border=true&amp;days=31" />
      <img src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=AksaNexus77&amp;bg_color=ffffff&amp;color=57606a&amp;title_color=1f2328&amp;line=0969da&amp;point=0969da&amp;area=true&amp;area_color=0969da&amp;grid=true&amp;hide_border=true&amp;days=31" width="100%" alt="Animated line graph of Akbar Ali's GitHub contributions over the last 31 days" />
    </picture>
  </a><br />
  <sub>Last 31 days · <a href="https://github.com/AksaNexus77">view full contribution history on GitHub</a></sub>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=AksaNexus77&amp;hide_border=true&amp;theme=github-dark" />
    <img src="https://streak-stats.demolab.com/?user=AksaNexus77&amp;hide_border=true&amp;theme=default" alt="Akbar Ali's contribution streak and totals" />
  </picture>
</p>

<details>
<summary>Static full-year contribution heatmap (fallback)</summary>
<br />
<p align="center">
  <a href="https://github.com/AksaNexus77">
    <img src="https://ghchart.rshah.org/3b82f6/AksaNexus77" width="100%" alt="Akbar Ali's GitHub contribution chart for the last year" />
  </a>
</p>
</details>

## Contact

<p align="center">
  <a href="https://www.linkedin.com/in/aksanexus7"><img src="https://img.shields.io/badge/LinkedIn-Akbar%20Ali-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:akbaralillc02@gmail.com"><img src="https://img.shields.io/badge/Email-akbaralillc02%40gmail.com-EA4335?style=for-the-badge&amp;logo=gmail&amp;logoColor=white" alt="Email" /></a>
  <a href="https://github.com/AksaNexus77"><img src="https://img.shields.io/badge/GitHub-AksaNexus77-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub" /></a>
</p>

<p align="center">
  <sub>Feel free to reach out about AI/ML projects, collaboration, or student tech communities.</sub>
</p>

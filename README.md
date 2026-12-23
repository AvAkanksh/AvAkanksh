<!--
  ┌──────────────────────────────────────────────────────────────────────┐
  │  Every visual on this page is a hand-built SVG living in ./assets.   │
  │  scripts/build_static.py  → hero, fetch card, project cards, footer  │
  │  scripts/build_stats.py   → live telemetry (refreshed by Actions)    │
  └──────────────────────────────────────────────────────────────────────┘
-->

<div align="center">

<a href="https://avakanksh.pp.ua">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Akanksh AV — quant researcher · low-latency C++ · ML × market microstructure" src="./assets/hero-dark.svg" width="100%">
  </picture>
</a>

<br>

<a href="https://avakanksh.pp.ua"><img src="https://img.shields.io/badge/portfolio-avakanksh.pp.ua-FFB020?style=for-the-badge&labelColor=0A0E13&logo=googlechrome&logoColor=FFB020" alt="Portfolio"></a>
<a href="https://linkedin.com/in/av-akanksh"><img src="https://img.shields.io/badge/linkedin-av--akanksh-FFB020?style=for-the-badge&labelColor=0A0E13&logo=linkedin&logoColor=FFB020" alt="LinkedIn"></a>
<a href="https://x.com/AvAkanksh"><img src="https://img.shields.io/badge/x-@AvAkanksh-FFB020?style=for-the-badge&labelColor=0A0E13&logo=x&logoColor=FFB020" alt="X"></a>
<a href="https://kaggle.com/avakanksh1"><img src="https://img.shields.io/badge/kaggle-avakanksh1-FFB020?style=for-the-badge&labelColor=0A0E13&logo=kaggle&logoColor=FFB020" alt="Kaggle"></a>
<a href="mailto:avakanksh1@gmail.com"><img src="https://img.shields.io/badge/mail-avakanksh1-FFB020?style=for-the-badge&labelColor=0A0E13&logo=gmail&logoColor=FFB020" alt="Email"></a>

<br>

<img src="https://komarev.com/ghpvc/?username=avakanksh&label=PROFILE%20VIEWS&color=FFB020&style=flat-square&labelColor=0A0E13" alt="profile views">
<img src="https://img.shields.io/github/followers/AvAkanksh?label=FOLLOWERS&style=flat-square&color=FFB020&labelColor=0A0E13" alt="followers">
<img src="https://img.shields.io/badge/STATUS-open%20to%20quant%20%2F%20systems%20roles-3FD07A?style=flat-square&labelColor=0A0E13" alt="status">

</div>

<br>

<!-- ───────────────────────────────────────────── 01 · whoami -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-about-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-about-light.svg">
  <img alt="01 // whoami" src="./assets/section-about-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/fetch-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/fetch-light.svg">
  <img alt="fastfetch: Manjaro Linux · MS by Research @ IIT Bombay (CMInDS, '27) · B.Tech EE @ IIT Tirupati ('22) · zsh + starship · Hyprland · C++20 / Python / JAX / PyTorch / DuckDB" src="./assets/fetch-dark.svg" width="100%">
</picture>

```cpp
// I write software the way trading systems want it: measured first, then made fast.
struct alignas(64) Akanksh {
    const char* now      = "MS by Research · CMInDS · IIT Bombay ('27)";
    const char* before   = "B.Tech Electrical Engineering · IIT Tirupati ('22)";
    const char* obsessed = "market microstructure, vol surfaces, lock-free data structures";
    const char* believes = "a benchmark without a correctness oracle is just a random number";
    const char* ask_me   = "linux rices, C++ codegen, options math, ML interviews";
};
```

<br>

<!-- ───────────────────────────────────────────── 02 · featured builds -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-projects-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-projects-light.svg">
  <img alt="02 // featured builds" src="./assets/section-projects-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/AvAkanksh/tick-ops"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-tick-ops-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-tick-ops-light.svg">
    <img alt="tick-ops: Arrow + Parquet + DuckDB tick-research stack benchmarked against pandas, Polars, ClickHouse and QuestDB" src="./assets/card-tick-ops-dark.svg" width="49%">
  </picture></a>
  <a href="https://github.com/AvAkanksh/lock-free-mpmc-queue"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-mpmc-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-mpmc-light.svg">
    <img alt="lock-free-mpmc-queue: C++20 Vyukov MPMC ring, p50 0.37µs, p99 −99.97% vs mutex" src="./assets/card-mpmc-dark.svg" width="49%">
  </picture></a>
  <a href="https://github.com/AvAkanksh/derivatives-pricing-and-volatility-research-platform"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-derivs-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-derivs-light.svg">
    <img alt="derivatives-pricing: JAX pricing engine with Black–Scholes, trees, Crank–Nicolson PDE, SVI and Dupire local vol" src="./assets/card-derivs-dark.svg" width="49%">
  </picture></a>
  <a href="https://github.com/AvAkanksh/ecpp"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-ecpp-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-ecpp-light.svg">
    <img alt="ecpp: Effective C++ reworked for the HFT hot path" src="./assets/card-ecpp-dark.svg" width="49%">
  </picture></a>
  <a href="https://avakanksh.pp.ua/learnml/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-learnml-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-learnml-light.svg">
    <img alt="learnml: ML interview field guide, 406 topics across 7 domains" src="./assets/card-learnml-dark.svg" width="49%">
  </picture></a>
  <a href="https://github.com/AvAkanksh/r-aloud"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-raloud-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/card-raloud-light.svg">
    <img alt="r-aloud: local neural text-to-speech browser extension for Chrome and Firefox" src="./assets/card-raloud-dark.svg" width="49%">
  </picture></a>
</p>

<details>
<summary><b>❯ ls ~/lab --more</b> &nbsp;<sub>side quests, experiments & things that taught me something</sub></summary>
<br>

| repo | what it is | stack |
|:--|:--|:--|
| [**mpv-youtube-search**](https://github.com/AvAkanksh/mpv-youtube-search) | search & play YouTube videos / playlists without leaving mpv | `Lua` `yt-dlp` |
| [**abacus_app**](https://github.com/AvAkanksh/abacus_app) | *Abacus Quest* — a playful soroban trainer for kids, first bead → Grand Master | `Flutter` `Dart` |
| [**TSNPaper**](https://avakanksh.github.io/TSNPaper/) | interactive simulations accompanying a quantum-mechanics research paper | `JavaScript` `p5.js` |
| [**Projective Composition of Diffusion Models**](https://github.com/AvAkanksh/Mechanisms-of-Projective-Composition-of-Diffusion-Models-Blog) | blog explainer on the mechanisms of projective composition in diffusion models | `HTML` `ML` |
| [**ML_Algorithms_From_Scratch**](https://github.com/AvAkanksh/ML_Algorithms_From_Scratch) | KNN, linear regression with a hand-rolled Adam & friends, built from first principles | `Python` `PyTorch` |
| [**Medical-Imaging-Course-Project**](https://github.com/AvAkanksh/Medical-Imaging-Course-Project) | re-implementation of BiO-Net (bi-directional O-shaped U-Net) for segmentation | `Python` `Deep Learning` |
| [**simple-tcp-chat-room-in-python**](https://github.com/AvAkanksh/simple-tcp-chat-room-in-python) | a multi-client chat room straight on raw TCP sockets | `Python` `sockets` |
| [**My-Python-Codes**](https://github.com/AvAkanksh/My-Python-Codes) | a drawer of scrapers & automations written for fun | `Python` `automation` |

</details>

<br>

<!-- ───────────────────────────────────────────── 03 · toolkit -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-stack-light.svg">
  <img alt="03 // toolkit" src="./assets/section-stack-dark.svg" width="100%">
</picture>

<div align="center">

<sub><code>LANGUAGES</code></sub><br>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=cpp,c,py,ts,js,lua,dart,java,bash,rust&theme=light&perline=10">
  <img alt="C++, C, Python, TypeScript, JavaScript, Lua, Dart, Java, Bash, Rust" src="https://skillicons.dev/icons?i=cpp,c,py,ts,js,lua,dart,java,bash,rust&theme=dark&perline=10">
</picture>

<sub><code>ML · QUANT · DATA</code></sub><br>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv,postgres,mysql,mongodb,redis,kafka&theme=light&perline=10">
  <img alt="PyTorch, TensorFlow, scikit-learn, OpenCV, PostgreSQL, MySQL, MongoDB, Redis, Kafka" src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv,postgres,mysql,mongodb,redis,kafka&theme=dark&perline=10">
</picture>
<br>
<img src="https://img.shields.io/badge/JAX-0A0E13?style=flat-square&logo=google&logoColor=FFB020" alt="JAX">
<img src="https://img.shields.io/badge/DuckDB-0A0E13?style=flat-square&logo=duckdb&logoColor=FFB020" alt="DuckDB">
<img src="https://img.shields.io/badge/Polars-0A0E13?style=flat-square&logo=polars&logoColor=FFB020" alt="Polars">
<img src="https://img.shields.io/badge/Apache%20Arrow-0A0E13?style=flat-square&logo=apache&logoColor=FFB020" alt="Apache Arrow">
<img src="https://img.shields.io/badge/ClickHouse-0A0E13?style=flat-square&logo=clickhouse&logoColor=FFB020" alt="ClickHouse">
<img src="https://img.shields.io/badge/QuestDB-0A0E13?style=flat-square&logo=databricks&logoColor=FFB020" alt="QuestDB">
<img src="https://img.shields.io/badge/pandas-0A0E13?style=flat-square&logo=pandas&logoColor=FFB020" alt="pandas">
<img src="https://img.shields.io/badge/NumPy-0A0E13?style=flat-square&logo=numpy&logoColor=FFB020" alt="NumPy">
<img src="https://img.shields.io/badge/Jupyter-0A0E13?style=flat-square&logo=jupyter&logoColor=FFB020" alt="Jupyter">

<sub><code>WEB · APPS · INFRA</code></sub><br>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=react,nodejs,fastapi,flask,django,flutter,docker,cloudflare,githubactions,cmake&theme=light&perline=10">
  <img alt="React, Node.js, FastAPI, Flask, Django, Flutter, Docker, Cloudflare, GitHub Actions, CMake" src="https://skillicons.dev/icons?i=react,nodejs,fastapi,flask,django,flutter,docker,cloudflare,githubactions,cmake&theme=dark&perline=10">
</picture>

<sub><code>DAILY DRIVER</code></sub><br>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=linux,arch,vim,vscode,git,github,latex&theme=light&perline=10">
  <img alt="Linux, Arch, Vim, VS Code, Git, GitHub, LaTeX" src="https://skillicons.dev/icons?i=linux,arch,vim,vscode,git,github,latex&theme=dark&perline=10">
</picture>
<br>
<img src="https://img.shields.io/badge/Manjaro-0A0E13?style=flat-square&logo=manjaro&logoColor=3FD07A" alt="Manjaro">
<img src="https://img.shields.io/badge/Hyprland-0A0E13?style=flat-square&logo=hyprland&logoColor=3CC8D8" alt="Hyprland">
<img src="https://img.shields.io/badge/zsh-0A0E13?style=flat-square&logo=zsh&logoColor=FFB020" alt="zsh">
<img src="https://img.shields.io/badge/Starship-0A0E13?style=flat-square&logo=starship&logoColor=FF5C5C" alt="Starship">
<img src="https://img.shields.io/badge/Ghostty-0A0E13?style=flat-square&logo=ghostty&logoColor=E6EDF3" alt="Ghostty">
<img src="https://img.shields.io/badge/kitty-0A0E13?style=flat-square&logo=gnometerminal&logoColor=A78BFA" alt="kitty">
<img src="https://img.shields.io/badge/tmux-0A0E13?style=flat-square&logo=tmux&logoColor=3FD07A" alt="tmux">

</div>

<br>

<!-- ───────────────────────────────────────────── 04 · telemetry -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-stats-light.svg">
  <img alt="04 // telemetry" src="./assets/section-stats-dark.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg">
  <img alt="GitHub telemetry: contributions, streaks, stars, contribution graph and language mix — refreshed every 12 hours" src="./assets/stats-dark.svg" width="100%">
</picture>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AvAkanksh/AvAkanksh/output/github-contribution-grid-snake-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AvAkanksh/AvAkanksh/output/github-contribution-grid-snake.svg">
    <img alt="snake eating my contribution graph" src="https://raw.githubusercontent.com/AvAkanksh/AvAkanksh/output/github-contribution-grid-snake-dark.svg" width="100%">
  </picture>
</p>

<br>

<!-- ───────────────────────────────────────────── 05 · connect -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-connect-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-connect-light.svg">
  <img alt="05 // open a socket" src="./assets/section-connect-dark.svg" width="100%">
</picture>

```bash
$ nc akanksh 443
> quant research, low-latency systems, ML x markets → let's talk.
> found a bug in my benchmark? even better → open an issue.
> just want to talk linux rices? → my DMs are open.
```

<div align="center">

<a href="https://avakanksh.pp.ua"><img src="https://img.shields.io/badge/❯%20portfolio-0A0E13?style=for-the-badge&logo=googlechrome&logoColor=FFB020" alt="portfolio"></a>
<a href="https://linkedin.com/in/av-akanksh"><img src="https://img.shields.io/badge/❯%20linkedin-0A0E13?style=for-the-badge&logo=linkedin&logoColor=FFB020" alt="linkedin"></a>
<a href="https://x.com/AvAkanksh"><img src="https://img.shields.io/badge/❯%20x.com-0A0E13?style=for-the-badge&logo=x&logoColor=FFB020" alt="x"></a>
<a href="mailto:avakanksh1@gmail.com"><img src="https://img.shields.io/badge/❯%20mail-0A0E13?style=for-the-badge&logo=gmail&logoColor=FFB020" alt="mail"></a>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg">
  <img alt="exit 0 — thanks for stopping by" src="./assets/footer-dark.svg" width="100%">
</picture>

<sub>every visual above is a hand-built SVG — generated by <a href="./scripts">./scripts</a>, refreshed by GitHub Actions. ⭐ a repo if something here was useful.</sub>

</div>

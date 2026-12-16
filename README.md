# 📊 StatPro MCA — Quantitative & Graphical Statistical Analytics Workbench

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly&logoColor=white)
![Academic Level](https://img.shields.io/badge/Academic%20Level-MCA%20Data%20Science-800020)

**StatPro MCA** is an interactive, modular web application built with **Python** and **Streamlit** for Master of Computer Applications (MCA) Data Science & Quantitative Analysis coursework (SPPU 2025 NEP Curriculum). It automates statistical computations across **ungrouped** and **grouped** datasets, renders **step-by-step LaTeX derivations**, generates interactive **Plotly visualizations**, and exports formatted **PDF Lab Reports**.

---

## ✨ Key Features & Analytical Modules

### 1. 🔢 Ungrouped (Individual) Series & Box-Plot Analyzer
* Computes **Arithmetic Mean** ($\Sigma X / N$), **Geometric Mean** ($GM$), **Harmonic Mean** ($HM$), **Median**, **Exact & Empirical Mode**, **Range**, **Quartile Deviation** ($QD$), **Mean Deviation** ($MD$), **Variance**, **Standard Deviation** ($\sigma$), **Coefficient of Variation** ($CV\%$), and **Skewness** (Karl Pearson & Bowley).
* Supports **manual entry** as well as **CSV / Excel (`.xlsx`) file uploads**.
* Generates a **5-Number Summary Box-and-Whisker Plot**, Frequency Histogram, and a **one-click downloadable PDF report**.

### 2. 📐 Grouped Continuous Series, Ogives & Skewness
* Editable frequency distribution table with automatic Midpoint ($X$), Class Width ($h$), Frequency Density, $fX$, Less-Than $CF$, and More-Than $CF$ calculations.
* Displays **step-by-step LaTeX formula substitutions** for Mean, Median, Mode, Quartile Deviation, SD, CV, and Skewness.
* Plots **Histogram + Frequency Polygon** and **Dual Ogive Intersection Curves** (for graphical Median verification).

### 3. 🔗 Correlation & Linear Regression
* Calculates **Karl Pearson’s $r$**, **Spearman’s Rank Correlation ($\rho$)** with rank difference tables ($D, D^2$), and regression coefficients ($b_{yx}, b_{xy}$).
* Outputs both regression equations ($Y$ on $X$ and $X$ on $Y$) alongside an interactive **OLS Regression Scatter Plot**.

### 4. 🎲 Probability, Bayes' Theorem & Combinatorics
* **Addition & Multiplication Theorems:** Computes $P(A \cup B)$, $P(\text{Neither } A \text{ nor } B)$, and conditional probability $P(A\vert{}B)$.
* **Bayes' Theorem Solver:** Interactive prior and likelihood sliders to compute posterior probability $P(A_1\vert{}B)$.
* **Combinatorics:** Instant Permutation ($^nP_r$) and Combination ($^nC_r$) calculator.

### 5. 📈 Probability Distributions & Empirical Rule Simulator
* **Binomial Distribution:** PMF chart, Mean ($np$), and Standard Deviation ($\sqrt{npq}$).
* **Poisson Distribution:** PMF chart, Mean ($m$), and Standard Deviation ($\sqrt{m}$).
* **Normal Distribution:** Standard $Z$-Score calculator ($Z = \frac{X-\mu}{\sigma}$), left/right tail probabilities, and **68.27% – 95.45% – 99.73% Empirical Rule** bell curve visualization.

### 6. 📉 Index Numbers & Time Series Analysis
* **Index Numbers:** Simple Aggregative, Average of Price Relatives, **Laspeyres**, **Paasche**, and **Fisher’s Ideal Index**.
* **Time Series:** Moving Average trend extraction ($k$-period smoothing) plotted against actual observations.

### 7. 🎨 Statistical Charts & Diagram Studio
* Interactive **Pie Chart** with exact sector angle computation ($\theta = \frac{\text{Value}}{\text{Total}} \times 360^\circ$), **Multiple Bar Diagrams**, and **Component (Subdivided) Bar Diagrams**.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Interface: Streamlit Web App] --> B{Data Input Layer}
    B -->|Manual Entry| C[Interactive Data Editor / Text Input]
    B -->|File Upload| D[CSV / Excel Parser via Pandas]
    
    C --> E[Core Statistical Engine: utils/stats_engine.py]
    D --> E
    
    subgraph Computational Modules
        E --> M1[Central Tendency & Dispersion]
        E --> M2[Correlation & OLS Regression]
        E --> M3[Probability, Bayes & Combinatorics]
        E --> M4[Binomial, Poisson & Normal Distributions]
        E --> M5[Index Numbers & Time Series MA]
    end
    
    M1 & M2 & M3 & M4 & M5 --> F[LaTeX Step-by-Step Formula Renderer]
    M1 & M2 & M3 & M4 & M5 --> G[Interactive Visualization Layer: Plotly]
    M1 & M2 & M3 & M4 & M5 --> H[PDF Report Generator: utils/pdf_exporter.py]
    
    H --> I[(Downloadable MCA Lab Report .PDF)]

    📁 Project Folder Structure

Plaintext
D:\MCA_Stats_Workbench\
├── .streamlit\
│   └── config.toml               # Custom Maroon & Gold dark UI theme
├── utils\
│   ├── stats_engine.py           # Core statistical & mathematical computation engine
│   └── pdf_exporter.py           # Automated PDF lab report generator (FPDF2)
├── app.py                        # Main Streamlit multi-module dashboard
├── requirements.txt              # Python package dependencies
├── student_analytics_500.csv     # Sample 500-row dataset for testing file uploads
├── README.md                     # Setup, execution & documentation guide
└── venv\

                         # Isolated Python virtual environment
## 🚀 How to Run This Project in VS Code
Step 1: Open Project Folder in VS Code
Open VS Code.

Go to File → Open Folder... and select D:\MCA_Stats_Workbench.

Open the integrated terminal using Ctrl + ~ (or Terminal → New Terminal).

## Step 2: Activate the Virtual Environment
In the VS Code PowerShell terminal, run:

PowerShell
.\venv\Scripts\Activate.ps1
(You should see (venv) appear at the beginning of your terminal prompt.)

## Step 3: Install Required Dependencies (If Running on a New PC)

PowerShell

pip install -r requirements.txt

##Step 4: Launch the Streamlit Application
PowerShell
streamlit run app.py
The dashboard will automatically open in your default browser at http://localhost:8501.

🛠️ Troubleshooting Common Errors
PowerShell Script Execution Error (Activate.ps1 cannot be loaded):
Run this command once in your terminal, then activate venv again:

PowerShell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Running with python app.py instead of streamlit run app.py:
Always use streamlit run app.py. Running python app.py directly will not launch the web server.

Port 8501 Already in Use:
Stop any previous instance using Ctrl + C in the terminal, or run on a different port:

PowerShell
streamlit run app.py --server.port 8502
👨‍💻 Author & Academic Context
Developed by: Vikram Thakur (MCA First Year)

Tech Stack: Python, Streamlit, Pandas, NumPy, SciPy, Plotly, FPDF2
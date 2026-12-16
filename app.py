import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
import math
from utils.stats_engine import (
    ungrouped_analysis, grouped_central_tendency,
    correlation_regression_analysis, index_numbers_analysis
)
from utils.pdf_exporter import generate_summary_pdf

st.set_page_config(page_title="StatPro MCA | Complete Statistical Suite", page_icon="📊", layout="wide")

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #4A0404 0%, #800020 55%, #B8860B 100%);
        padding: 1.4rem; border-radius: 12px; margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.45);
    }
    .main-header h1 { color: #FFFFFF; margin: 0; font-size: 1.9rem; }
    .main-header p { color: #F5DEB3; margin: 0.3rem 0 0 0; font-size: 0.95rem; }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #16181F 0%, #26070E 100%);
        border-right: 1px solid #800020;
    }
    .sidebar-brand {
        background: linear-gradient(135deg, #800020 0%, #4A0404 100%);
        border: 1px solid #D4AF37;
        border-radius: 12px;
        padding: 14px;
        text-align: center;
        margin-bottom: 16px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.5);
    }
    .sidebar-brand h2 { color: #FFFFFF; font-size: 1.25rem; margin: 0; letter-spacing: 0.5px; }
    .sidebar-brand span { color: #D4AF37; font-size: 0.78rem; font-weight: 600; }

    div[role="radiogroup"] > label {
        background-color: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(212, 175, 55, 0.25);
        border-radius: 10px;
        padding: 10px 12px !important;
        margin-bottom: 8px;
        transition: all 0.2s ease;
    }
    div[role="radiogroup"] > label:hover {
        background-color: rgba(128, 0, 32, 0.45);
        border-color: #D4AF37;
        transform: translateX(3px);
    }
    .arch-box {
        background-color: #12141A;
        border: 1px solid #D4AF37;
        border-radius: 10px;
        padding: 12px;
        margin-top: 12px;
        font-size: 0.82rem;
        color: #E0E0E0;
    }
    .arch-step {
        background: #2A0810;
        border-left: 3px solid #D4AF37;
        padding: 5px 8px;
        margin: 5px 0;
        border-radius: 4px;
    }
</style>
<div class="main-header">
    <h1>📊 StatPro MCA — Complete Quantitative & Graphical Analytics Workbench</h1>
    <p>Ungrouped & Grouped Data • File Upload (CSV/Excel) • Full Graphical Studio • One-Click PDF Report Export</p>
</div>
""", unsafe_allow_html=True)

# Upgraded Sidebar Navigation
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <h2>🎓 StatPro MCA Suite</h2>
        <span>SPPU 2025 NEP • Data Science Lab</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**📌 SELECT ANALYTICAL MODULE**")
    module_map = {
        "📊 1. Ungrouped & Box-Plot": "1. Ungrouped Data & Box-Plot Analyzer",
        "📐 2. Grouped, Ogives & Skew": "2. Grouped Series, Ogives & Skewness",
        "🔗 3. Correlation & Regression": "3. Correlation & Linear Regression",
        "🎲 4. Probability & Bayes Rule": "4. Probability, Bayes & Combinatorics",
        "📈 5. Binomial, Poisson, Normal": "5. Probability Distributions (Binomial, Poisson, Normal)",
        "📉 6. Index & Time Series": "6. Index Numbers & Time Series Analysis",
        "🎨 7. Charts & Diagram Studio": "7. Statistical Charts & Diagram Studio"
    }
    selected_label = st.radio("Navigation", list(module_map.keys()), label_visibility="collapsed")
    module = module_map[selected_label]

    st.markdown("""
    <div class="arch-box">
        <strong style="color:#D4AF37;">⚙️ SYSTEM PIPELINE</strong>
        <div class="arch-step">1️⃣ <b>Input:</b> Manual / CSV / Excel</div>
        <div class="arch-step">2️⃣ <b>Engine:</b> NumPy + SciPy + Stats</div>
        <div class="arch-step">3️⃣ <b>Visuals:</b> Interactive Plotly</div>
        <div class="arch-step">4️⃣ <b>Output:</b> LaTeX + PDF Report</div>
    </div>
    """, unsafe_allow_html=True)

# ==============================================================================
# MODULE 1: UNGROUPED DATA (INDIVIDUAL SERIES) + FILE UPLOAD + PDF EXPORT
# ==============================================================================
if module == "1. Ungrouped Data & Box-Plot Analyzer":
    st.subheader("🔢 Ungrouped (Individual) Series & Complete Dispersion")
    
    input_mode = st.radio("Data Source:", ["Manual Entry", "Upload CSV / Excel File"], horizontal=True)
    raw_values = []
    
    if input_mode == "Manual Entry":
        txt = st.text_area("Enter comma-separated observations (X):", "12, 15, 18, 20, 22, 22, 25, 28, 30, 35, 42, 60")
        try:
            raw_values = [float(x.strip()) for x in txt.split(",") if x.strip()]
        except ValueError:
            st.error("Please enter valid numeric values separated by commas.")
    else:
        up_file = st.file_uploader("Upload CSV or Excel (.xlsx)", type=["csv", "xlsx"])
        if up_file:
            df_up = pd.read_csv(up_file) if up_file.name.endswith(".csv") else pd.read_excel(up_file)
            num_cols = df_up.select_dtypes(include=np.number).columns.tolist()
            if num_cols:
                sel_col = st.selectbox("Select Numeric Column for Analysis:", num_cols)
                raw_values = df_up[sel_col].dropna().tolist()
            else:
                st.warning("Uploaded file mein koi numeric column nahi mila.")

    if len(raw_values) >= 2:
        res = ungrouped_analysis(raw_values)
        
        st.markdown("#### 📌 Measures of Central Tendency")
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Arithmetic Mean (ΣX/N)", f"{res['Mean']:.4f}")
        c2.metric("Geometric Mean (GM)", f"{res['GM']:.4f}" if not np.isnan(res['GM']) else "N/A (≤0)")
        c3.metric("Harmonic Mean (HM)", f"{res['HM']:.4f}" if not np.isnan(res['HM']) else "N/A (≤0)")
        c4.metric("Median Position (N+1)/2", f"{res['Median']:.4f}")
        c5.metric(f"Mode ({res['Mode_Type']})", f"{res['Mode']:.4f}")
        
        st.markdown("#### 📏 Measures of Dispersion & Skewness")
        d1, d2, d3, d4, d5, d6 = st.columns(6)
        d1.metric("Range (L - S)", f"{res['Range']:.2f}", f"Coeff: {res['Coeff_Range']:.3f}")
        d2.metric("Quartile Dev. (Q3-Q1)/2", f"{res['QD']:.4f}", f"Coeff: {res['Coeff_QD']:.3f}")
        d3.metric("Mean Dev. (from Mean)", f"{res['MD_Mean']:.4f}")
        d4.metric("Std. Deviation (σ)", f"{res['SD']:.4f}", f"Var: {res['Variance']:.2f}")
        d5.metric("Coeff. of Var. (CV)", f"{res['CV']:.2f}%")
        d6.metric("Karl Pearson Skewness", f"{res['KP_Skew']:.4f}", f"Bowley: {res['Bowley_Skew']:.3f}")

        g1, g2 = st.columns(2)
        with g1:
            fig_box = go.Figure()
            fig_box.add_trace(go.Box(
                x=res["sorted"], name="Data Series", boxpoints="all", jitter=0.3,
                marker_color="#D4AF37", line_color="#800020"
            ))
            fig_box.update_layout(
                title=f"Box-and-Whisker Plot (Min={res['Min']}, Q1={res['Q1']:.2f}, Med={res['Median']:.2f}, Q3={res['Q3']:.2f}, Max={res['Max']})",
                template="plotly_dark", height=360
            )
            st.plotly_chart(fig_box, use_container_width=True)
        with g2:
            fig_hist = px.histogram(
                x=res["sorted"], nbins=min(10, len(res["sorted"])),
                title="Frequency Histogram with Mean & Median Markers",
                color_discrete_sequence=["#800020"]
            )
            fig_hist.add_vline(x=res["Mean"], line_dash="dash", line_color="#D4AF37", annotation_text="Mean")
            fig_hist.add_vline(x=res["Median"], line_dash="dot", line_color="#00FFAA", annotation_text="Median")
            fig_hist.update_layout(template="plotly_dark", height=360)
            st.plotly_chart(fig_hist, use_container_width=True)

        pdf_bytes = generate_summary_pdf(
            "Ungrouped Statistical Analysis",
            {
                "Sample Size (N)": res["N"], "Arithmetic Mean": res["Mean"],
                "Geometric Mean": res["GM"], "Harmonic Mean": res["HM"],
                "Median": res["Median"], "Mode": res["Mode"],
                "Range": res["Range"], "Quartile Deviation": res["QD"],
                "Mean Deviation": res["MD_Mean"], "Variance": res["Variance"],
                "Standard Deviation": res["SD"], "Coefficient of Variation (%)": res["CV"],
                "Karl Pearson Skewness": res["KP_Skew"], "Bowley Skewness": res["Bowley_Skew"]
            }
        )
        st.download_button("📥 Download Complete PDF Report", data=pdf_bytes, file_name="Ungrouped_Stats_Report.pdf", mime="application/pdf")

# ==============================================================================
# MODULE 2: GROUPED SERIES, OGIVES & SKEWNESS
# ==============================================================================
elif module == "2. Grouped Series, Ogives & Skewness":
    st.subheader("📐 Grouped Continuous Series, Ogive Curves & Skewness")
    
    up_grp = st.file_uploader("Optional: Upload CSV/Excel with columns (Lower, Upper, Frequency)", type=["csv", "xlsx"])
    if up_grp:
        edited_df = pd.read_csv(up_grp) if up_grp.name.endswith(".csv") else pd.read_excel(up_grp)
    else:
        default_data = pd.DataFrame({
            "Lower": [10, 20, 30, 40, 50, 60],
            "Upper": [20, 30, 40, 50, 60, 70],
            "Frequency": [8, 15, 25, 20, 12, 5]
        })
        edited_df = st.data_editor(default_data, num_rows="dynamic", use_container_width=True)

    res = grouped_central_tendency(edited_df)
    
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Mean (ΣfX/N)", f"{res['Mean']:.2f}")
    c2.metric("Median", f"{res['Median']:.2f}")
    c3.metric("Mode", f"{res['Mode']:.2f}")
    c4.metric("Quartile Dev.", f"{res['QD']:.2f}")
    c5.metric("Std. Dev (σ)", f"{res['SD']:.2f}")
    c6.metric("Coeff. of Var.", f"{res['CV']:.2f}%")

    with st.expander("🧮 View Complete Formula & Step-by-Step Working", expanded=True):
        col_a, col_b = st.columns(2)
        with col_a:
            st.latex(r"\bar{x} = \frac{\Sigma fX}{N} \quad | \quad M = L + \left[\frac{\frac{N}{2} - CF}{f}\right]h")
            st.code(f"{res['steps']['Mean']}\n{res['steps']['Median']}\n{res['steps']['Mode']}")
        with col_b:
            st.latex(r"\sigma = \sqrt{\frac{\Sigma fd^2}{N}} \quad | \quad Sk_p = \frac{\text{Mean} - \text{Mode}}{\sigma}")
            st.code(f"{res['steps']['QD']}\n{res['steps']['SD']}\n{res['steps']['Skewness']}")

    g1, g2 = st.columns(2)
    with g1:
        fig_poly = go.Figure()
        fig_poly.add_trace(go.Bar(
            x=res["table"]["Midpoint (X)"], y=res["table"]["Frequency"],
            name="Histogram", marker_color="#800020", opacity=0.75
        ))
        fig_poly.add_trace(go.Scatter(
            x=res["table"]["Midpoint (X)"], y=res["table"]["Frequency"],
            mode="lines+markers", name="Frequency Polygon", line=dict(color="#D4AF37", width=3)
        ))
        fig_poly.update_layout(title="Histogram & Frequency Polygon", template="plotly_dark", height=380)
        st.plotly_chart(fig_poly, use_container_width=True)

    with g2:
        fig_ogive = go.Figure()
        fig_ogive.add_trace(go.Scatter(
            x=res["table"]["Upper"], y=res["table"]["Less_Than_CF"],
            mode="lines+markers", name="Less-Than Ogive", line=dict(color="#D4AF37", width=3)
        ))
        fig_ogive.add_trace(go.Scatter(
            x=res["table"]["Lower"], y=res["table"]["More_Than_CF"],
            mode="lines+markers", name="More-Than Ogive", line=dict(color="#00CED1", width=3)
        ))
        fig_ogive.add_vline(x=res["Median"], line_dash="dash", line_color="#FF4B4B", annotation_text=f"Median={res['Median']:.2f}")
        fig_ogive.update_layout(title="Less-Than & More-Than Ogive Intersection (Graphical Median)", template="plotly_dark", height=380)
        st.plotly_chart(fig_ogive, use_container_width=True)

    st.dataframe(res["table"], use_container_width=True)
    
    pdf_grp = generate_summary_pdf(
        "Grouped Frequency Distribution Report",
        {"Total Frequency (N)": res["N"], "Mean": res["Mean"], "Median": res["Median"], "Mode": res["Mode"],
         "Q1": res["Q1"], "Q3": res["Q3"], "Quartile Deviation": res["QD"], "Mean Deviation": res["MD_Mean"],
         "Variance": res["Variance"], "Standard Deviation": res["SD"], "CV (%)": res["CV"],
         "Karl Pearson Skewness": res["KP_Skew"], "Bowley Skewness": res["Bowley_Skew"]},
        res["steps"]
    )
    st.download_button("📥 Download Grouped Analysis PDF", data=pdf_grp, file_name="Grouped_Stats_Report.pdf", mime="application/pdf")

# ==============================================================================
# MODULE 3: CORRELATION & LINEAR REGRESSION
# ==============================================================================
elif module == "3. Correlation & Linear Regression":
    st.subheader("🔗 Karl Pearson, Spearman Rank & Regression Equations")
    c1, c2 = st.columns(2)
    x_input = c1.text_input("X Series:", "65, 66, 67, 67, 68, 69, 70, 72")
    y_input = c2.text_input("Y Series:", "67, 68, 65, 68, 72, 72, 69, 71")
    
    x_vals = [float(i.strip()) for i in x_input.split(",") if i.strip()]
    y_vals = [float(i.strip()) for i in y_input.split(",") if i.strip()]
    
    if len(x_vals) == len(y_vals) and len(x_vals) >= 3:
        res = correlation_regression_analysis(x_vals, y_vals)
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Karl Pearson's r", f"{res['pearson_r']:.4f}")
        m2.metric("Spearman Rank ρ", f"{res['spearman_rho']:.4f}")
        m3.metric("Reg. Coeff (byx)", f"{res['byx']:.4f}")
        m4.metric("Reg. Coeff (bxy)", f"{res['bxy']:.4f}")
        
        st.info(f"**Regression Line Y on X:** `{res['eq_y_on_x']}`\n\n**Regression Line X on Y:** `{res['eq_x_on_y']}`")
        st.latex(r"r = \sqrt{b_{yx} \times b_{xy}} \quad | \quad \rho = 1 - \frac{6\Sigma D^2}{N(N^2 - 1)}")
        
        left, right = st.columns([1.2, 1])
        with left:
            st.dataframe(res["df"], use_container_width=True)
        with right:
            fig = px.scatter(res["df"], x="X", y="Y", trendline="ols", title="Bivariate Scatter & OLS Regression Line", color_discrete_sequence=["#D4AF37"])
            fig.update_layout(template="plotly_dark")
            st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# MODULE 4: PROBABILITY, BAYES & COMBINATORICS
# ==============================================================================
elif module == "4. Probability, Bayes & Combinatorics":
    st.subheader("🎲 Probability Theorems, Bayes' Rule & Permutations/Combinations")
    t1, t2, t3 = st.tabs(["Addition & Multiplication Theorems", "Bayes' Theorem Solver", "Permutation (nPr) & Combination (nCr)"])
    
    with t1:
        c1, c2, c3 = st.columns(3)
        pa = c1.slider("P(A)", 0.0, 1.0, 0.40)
        pb = c2.slider("P(B)", 0.0, 1.0, 0.50)
        pab = c3.slider("P(A ∩ B)", 0.0, min(pa, pb), 0.15)
        
        union_p = pa + pb - pab
        neither_p = 1 - union_p
        cond_a_b = pab / pb if pb > 0 else 0
        
        k1, k2, k3 = st.columns(3)
        k1.metric("P(A ∪ B) [Addition]", f"{union_p:.4f}")
        k2.metric("P(Neither A nor B)", f"{neither_p:.4f}")
        k3.metric("Conditional P(A | B)", f"{cond_a_b:.4f}")
        st.latex(r"P(A \cup B) = P(A) + P(B) - P(A \cap B) \quad | \quad P(A|B) = \frac{P(A \cap B)}{P(B)}")
        
    with t2:
        b1, b2 = st.columns(2)
        pa1 = b1.slider("Prior P(A₁)", 0.01, 0.99, 0.60)
        pa2 = 1.0 - pa1
        b2.metric("Prior P(A₂)", f"{pa2:.2f}")
        pba1 = b1.slider("Likelihood P(B | A₁)", 0.01, 1.0, 0.03)
        pba2 = b2.slider("Likelihood P(B | A₂)", 0.01, 1.0, 0.05)
        post = (pa1 * pba1) / ((pa1 * pba1) + (pa2 * pba2))
        st.latex(r"P(A_1|B) = \frac{P(A_1)P(B|A_1)}{P(A_1)P(B|A_1) + P(A_2)P(B|A_2)} = " + f"{post:.4f}")
        
    with t3:
        p1, p2 = st.columns(2)
        n_val = p1.number_input("Total Items (n):", min_value=1, max_value=50, value=10)
        r_val = p2.number_input("Selected/Arranged (r):", min_value=0, max_value=int(n_val), value=3)
        npr = math.perm(int(n_val), int(r_val))
        ncr = math.comb(int(n_val), int(r_val))
        c1, c2 = st.columns(2)
        c1.metric(f"Permutation ({n_val}P{r_val})", f"{npr:,}")
        c2.metric(f"Combination ({n_val}C{r_val})", f"{ncr:,}")
        st.latex(r"^nP_r = \frac{n!}{(n-r)!} \quad | \quad ^nC_r = \frac{n!}{r!(n-r)!} \quad | \quad ^nP_r = ^nC_r \times r!")

# ==============================================================================
# MODULE 5: PROBABILITY DISTRIBUTIONS
# ==============================================================================
elif module == "5. Probability Distributions (Binomial, Poisson, Normal)":
    st.subheader("📈 Theoretical Distributions & Empirical Rule Visualizer")
    dist = st.selectbox("Select Distribution:", ["Binomial Distribution", "Poisson Distribution", "Normal Distribution (Empirical Rule)"])
    
    if dist == "Binomial Distribution":
        c1, c2, c3 = st.columns(3)
        n = c1.number_input("Trials (n):", 1, 100, 12)
        p = c2.slider("Success Prob (p):", 0.01, 0.99, 0.40)
        r = c3.number_input("Successes (r):", 0, int(n), 5)
        q = 1 - p
        pmf = stats.binom.pmf(r, n, p)
        k1, k2, k3 = st.columns(3)
        k1.metric("Mean (np)", f"{n*p:.2f}")
        k2.metric("Std Dev √(npq)", f"{np.sqrt(n*p*q):.4f}")
        k3.metric(f"P(X = {r})", f"{pmf:.4f}")
        fig = px.bar(x=np.arange(0, n+1), y=stats.binom.pmf(np.arange(0, n+1), n, p), title="Binomial PMF", color_discrete_sequence=["#800020"])
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
        
    elif dist == "Poisson Distribution":
        c1, c2 = st.columns(2)
        m = c1.number_input("Mean Rate (m):", 0.1, 50.0, 3.5)
        r = c2.number_input("Events (r):", 0, 50, 2)
        pmf = stats.poisson.pmf(r, m)
        k1, k2, k3 = st.columns(3)
        k1.metric("Mean (m)", f"{m:.2f}")
        k2.metric("Std Dev (√m)", f"{np.sqrt(m):.4f}")
        k3.metric(f"P(X = {r})", f"{pmf:.4f}")
        x_ax = np.arange(0, int(m*3)+6)
        fig = px.bar(x=x_ax, y=stats.poisson.pmf(x_ax, m), title="Poisson PMF", color_discrete_sequence=["#D4AF37"])
        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        c1, c2, c3 = st.columns(3)
        mu = c1.number_input("Mean (μ):", value=100.0)
        sigma = c2.number_input("Std Dev (σ):", min_value=0.1, value=15.0)
        x_v = c3.number_input("Value (X):", value=120.0)
        z = (x_v - mu) / sigma
        k1, k2, k3 = st.columns(3)
        k1.metric("Z-Score", f"{z:.4f}")
        k2.metric("68.27% Range (μ ± 1σ)", f"[{mu-sigma:.1f}, {mu+sigma:.1f}]")
        k3.metric("95.45% Range (μ ± 2σ)", f"[{mu-2*sigma:.1f}, {mu+2*sigma:.1f}]")
        x_c = np.linspace(mu - 4*sigma, mu + 4*sigma, 400)
        y_c = stats.norm.pdf(x_c, mu, sigma)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_c, y=y_c, fill="tozeroy", name="Normal Curve", line=dict(color="#D4AF37")))
        fig.add_vline(x=x_v, line_dash="dash", line_color="#FF4B4B", annotation_text=f"Z={z:.2f}")
        fig.update_layout(title="Normal Distribution & Empirical Rule (68-95-99.7)", template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)

# ==============================================================================
# MODULE 6: INDEX NUMBERS & TIME SERIES
# ==============================================================================
elif module == "6. Index Numbers & Time Series Analysis":
    st.subheader("📉 Index Numbers (Laspeyres, Paasche, Fisher) & Time Series")
    t1, t2 = st.tabs(["Price & Quantity Index Numbers", "Time Series Moving Average"])
    
    with t1:
        idx_df = pd.DataFrame({
            "Commodity": ["Rice", "Wheat", "Sugar", "Oil"],
            "Base_Price (P0)": [40, 30, 35, 110],
            "Base_Qty (Q0)": [10, 15, 8, 5],
            "Curr_Price (P1)": [52, 36, 42, 140],
            "Curr_Qty (Q1)": [12, 16, 10, 6]
        })
        ed_idx = st.data_editor(idx_df, num_rows="dynamic", use_container_width=True)
        res_idx = index_numbers_analysis(ed_idx)
        
        i1, i2, i3, i4 = st.columns(4)
        i1.metric("Simple Aggregative", f"{res_idx['Simple_Agg']:.2f}")
        i2.metric("Laspeyres Index", f"{res_idx['Laspeyres']:.2f}")
        i3.metric("Paasche Index", f"{res_idx['Paasche']:.2f}")
        i4.metric("Fisher's Ideal Index", f"{res_idx['Fisher']:.2f}")
        st.latex(r"\text{Fisher's Ideal Index} = \sqrt{\text{Laspeyres} \times \text{Paasche}} = \sqrt{\frac{\Sigma P_1 Q_0}{\Sigma P_0 Q_0} \times \frac{\Sigma P_1 Q_1}{\Sigma P_0 Q_1}} \times 100")
        st.dataframe(res_idx["table"], use_container_width=True)
        
    with t2:
        ts_input = st.text_input("Enter Time Series Data (Y):", "120, 135, 128, 150, 165, 158, 180, 195, 188, 210")
        win = st.slider("Moving Average Period (k):", 2, 5, 3)
        y_ts = [float(i.strip()) for i in ts_input.split(",") if i.strip()]
        ts_df = pd.DataFrame({"Period (t)": range(1, len(y_ts)+1), "Actual (Y)": y_ts})
        ts_df[f"{win}-Period MA (Trend T)"] = ts_df["Actual (Y)"].rolling(window=win, center=True).mean()
        
        fig_ts = go.Figure()
        fig_ts.add_trace(go.Scatter(x=ts_df["Period (t)"], y=ts_df["Actual (Y)"], mode="lines+markers", name="Actual Series (Y)"))
        fig_ts.add_trace(go.Scatter(x=ts_df["Period (t)"], y=ts_df[f"{win}-Period MA (Trend T)"], mode="lines+markers", name="Trend (Moving Avg)", line=dict(color="#D4AF37", width=3)))
        fig_ts.update_layout(title="Time Series Decomposition: Actual vs Moving Average Trend", template="plotly_dark")
        st.plotly_chart(fig_ts, use_container_width=True)

# ==============================================================================
# MODULE 7: STATISTICAL CHARTS & DIAGRAM STUDIO
# ==============================================================================
elif module == "7. Statistical Charts & Diagram Studio":
    st.subheader("🎨 Statistical Diagrams (Pie Sector Angles, Component & Multiple Bars)")
    chart_df = pd.DataFrame({
        "Category": ["IT & Software", "Finance", "Healthcare", "Manufacturing", "Retail"],
        "Series_A (2025)": [450, 320, 280, 210, 190],
        "Series_B (2026)": [580, 390, 340, 230, 240]
    })
    ed_chart = st.data_editor(chart_df, num_rows="dynamic", use_container_width=True)
    ed_chart["Sector_Angle_2026 (°)"] = (ed_chart["Series_B (2026)"] / ed_chart["Series_B (2026)"].sum()) * 360
    
    c1, c2 = st.columns(2)
    with c1:
        fig_pie = px.pie(ed_chart, names="Category", values="Series_B (2026)", title="Pie Chart (Sector Angle = Value/Total × 360°)", hole=0.35)
        fig_pie.update_layout(template="plotly_dark")
        st.plotly_chart(fig_pie, use_container_width=True)
        st.dataframe(ed_chart[["Category", "Series_B (2026)", "Sector_Angle_2026 (°)"]], use_container_width=True)
        
    with c2:
        bar_mode = st.radio("Bar Diagram Type:", ["Multiple Bar Diagram (Grouped)", "Component / Subdivided Bar (Stacked)"], horizontal=True)
        bmode = "group" if "Multiple" in bar_mode else "stack"
        fig_bar = go.Figure(data=[
            go.Bar(name="2025", x=ed_chart["Category"], y=ed_chart["Series_A (2025)"], marker_color="#800020"),
            go.Bar(name="2026", x=ed_chart["Category"], y=ed_chart["Series_B (2026)"], marker_color="#D4AF37")
        ])
        fig_bar.update_layout(barmode=bmode, title=bar_mode, template="plotly_dark")
        st.plotly_chart(fig_bar, use_container_width=True)

import numpy as np
import pandas as pd
from scipy import stats
import math

def ungrouped_analysis(data):
    """Individual / Ungrouped series ke saare formulas aur steps calculate karta hai"""
    arr = np.sort(np.array(data, dtype=float))
    n = len(arr)
    mean_am = np.mean(arr)
    
    # Geometric & Harmonic Mean (only for positive values)
    if np.all(arr > 0):
        gm = stats.gmean(arr)
        hm = stats.hmean(arr)
    else:
        gm, hm = np.nan, np.nan
        
    median = np.median(arr)
    mode_res = stats.mode(arr, keepdims=True)
    mode_val = mode_res.mode[0] if mode_res.count[0] > 1 else (3 * median - 2 * mean_am)
    mode_type = "Exact Mode" if mode_res.count[0] > 1 else "Empirical (3M - 2X̄)"
    
    # Dispersion
    min_v, max_v = np.min(arr), np.max(arr)
    rng = max_v - min_v
    coeff_rng = (max_v - min_v) / (max_v + min_v) if (max_v + min_v) != 0 else 0
    
    q1 = np.percentile(arr, 25)
    q3 = np.percentile(arr, 75)
    iqr = q3 - q1
    qd = iqr / 2
    coeff_qd = (q3 - q1) / (q3 + q1) if (q3 + q1) != 0 else 0
    
    md_mean = np.mean(np.abs(arr - mean_am))
    md_med = np.mean(np.abs(arr - median))
    
    var_pop = np.var(arr, ddof=0)
    sd_pop = np.sqrt(var_pop)
    cv = (sd_pop / mean_am) * 100 if mean_am != 0 else 0
    
    # Skewness
    kp_skew = (mean_am - mode_val) / sd_pop if sd_pop != 0 else 0
    bowley_skew = (q3 + q1 - 2 * median) / (q3 - q1) if (q3 - q1) != 0 else 0
    
    return {
        "sorted": arr, "N": n, "Mean": mean_am, "GM": gm, "HM": hm,
        "Median": median, "Mode": mode_val, "Mode_Type": mode_type,
        "Min": min_v, "Max": max_v, "Range": rng, "Coeff_Range": coeff_rng,
        "Q1": q1, "Q3": q3, "IQR": iqr, "QD": qd, "Coeff_QD": coeff_qd,
        "MD_Mean": md_mean, "MD_Median": md_med, "Variance": var_pop,
        "SD": sd_pop, "CV": cv, "KP_Skew": kp_skew, "Bowley_Skew": bowley_skew
    }

def grouped_central_tendency(df):
    """Grouped continuous series ke saare formulas aur steps calculate karta hai"""
    df = df.copy()
    df["Midpoint (X)"] = (df["Lower"] + df["Upper"]) / 2
    df["Width (h)"] = df["Upper"] - df["Lower"]
    df["Freq Density"] = df["Frequency"] / df["Width (h)"]
    df["fX"] = df["Frequency"] * df["Midpoint (X)"]
    df["Less_Than_CF"] = df["Frequency"].cumsum()
    df["More_Than_CF"] = df["Frequency"][::-1].cumsum()[::-1]
    
    N = df["Frequency"].sum()
    mean = df["fX"].sum() / N
    
    # Median
    median_pos = N / 2
    med_idx = df[df["Less_Than_CF"] >= median_pos].index[0]
    L_med = df.loc[med_idx, "Lower"]
    cf_prev = df.loc[med_idx - 1, "Less_Than_CF"] if med_idx > 0 else 0
    f_med = df.loc[med_idx, "Frequency"]
    h_med = df.loc[med_idx, "Width (h)"]
    median = L_med + ((median_pos - cf_prev) / f_med) * h_med
    
    # Mode
    mod_idx = df["Frequency"].idxmax()
    L_mod = df.loc[mod_idx, "Lower"]
    f1 = df.loc[mod_idx, "Frequency"]
    f0 = df.loc[mod_idx - 1, "Frequency"] if mod_idx > 0 else 0
    f2 = df.loc[mod_idx + 1, "Frequency"] if mod_idx < len(df) - 1 else 0
    h_mod = df.loc[mod_idx, "Width (h)"]
    denom = (2 * f1 - f0 - f2)
    mode = L_mod + ((f1 - f0) / denom) * h_mod if denom != 0 else np.nan
    
    # Quartiles
    def get_quartile(q_pos):
        q_idx = df[df["Less_Than_CF"] >= q_pos].index[0]
        L_q = df.loc[q_idx, "Lower"]
        cf_p = df.loc[q_idx - 1, "Less_Than_CF"] if q_idx > 0 else 0
        f_q = df.loc[q_idx, "Frequency"]
        h_q = df.loc[q_idx, "Width (h)"]
        return L_q + ((q_pos - cf_p) / f_q) * h_q

    q1 = get_quartile(N / 4)
    q3 = get_quartile(3 * N / 4)
    qd = (q3 - q1) / 2
    coeff_qd = (q3 - q1) / (q3 + q1) if (q3 + q1) != 0 else 0
    
    # Dispersion & Skewness
    df["|X - Mean|"] = np.abs(df["Midpoint (X)"] - mean)
    df["f|X - Mean|"] = df["Frequency"] * df["|X - Mean|"]
    md_mean = df["f|X - Mean|"].sum() / N
    
    df["d"] = df["Midpoint (X)"] - mean
    df["fd2"] = df["Frequency"] * (df["d"] ** 2)
    variance = df["fd2"].sum() / N
    sd = np.sqrt(variance)
    cv = (sd / mean) * 100 if mean != 0 else 0
    
    kp_skew = (mean - mode) / sd if sd != 0 else 0
    bowley_skew = (q3 + q1 - 2 * median) / (q3 - q1) if (q3 - q1) != 0 else 0
    
    return {
        "table": df, "N": N, "Mean": mean, "Median": median, "Mode": mode,
        "Q1": q1, "Q3": q3, "QD": qd, "Coeff_QD": coeff_qd,
        "MD_Mean": md_mean, "Variance": variance, "SD": sd, "CV": cv,
        "KP_Skew": kp_skew, "Bowley_Skew": bowley_skew,
        "steps": {
            "Mean": f"ΣfX / N = {df['fX'].sum():.2f} / {N} = {mean:.4f}",
            "Median": f"L + [(N/2 - CF)/f] × h = {L_med} + [({median_pos} - {cf_prev})/{f_med}] × {h_med} = {median:.4f}",
            "Mode": f"L + [(f1 - f0)/(2f1 - f0 - f2)] × h = {L_mod} + [({f1} - {f0})/(2({f1}) - {f0} - {f2})] × {h_mod} = {mode:.4f}",
            "QD": f"(Q3 - Q1) / 2 = ({q3:.2f} - {q1:.2f}) / 2 = {qd:.4f} | Coeff QD = {coeff_qd:.4f}",
            "MD": f"Σf|X - Mean| / N = {df['f|X - Mean|'].sum():.2f} / {N} = {md_mean:.4f}",
            "SD": f"√(Σfd² / N) = √({df['fd2'].sum():.2f} / {N}) = {sd:.4f} | Variance = {variance:.4f}",
            "CV": f"(SD / Mean) × 100 = ({sd:.4f} / {mean:.4f}) × 100 = {cv:.2f}%",
            "Skewness": f"Karl Pearson = (Mean - Mode)/SD = {kp_skew:.4f} | Bowley = (Q3 + Q1 - 2Med)/(Q3 - Q1) = {bowley_skew:.4f}"
        }
    }

def correlation_regression_analysis(x, y):
    """Karl Pearson r, Spearman Rank, aur Regression Equations (Y on X, X on Y)"""
    x, y = np.array(x, dtype=float), np.array(y, dtype=float)
    n = len(x)
    mean_x, mean_y = np.mean(x), np.mean(y)
    sd_x, sd_y = np.std(x, ddof=0), np.std(y, ddof=0)
    
    r_pearson, p_val = stats.pearsonr(x, y)
    
    # Regression coefficients
    byx = r_pearson * (sd_y / sd_x) if sd_x != 0 else 0
    bxy = r_pearson * (sd_x / sd_y) if sd_y != 0 else 0
    
    # Spearman Rank
    rx = stats.rankdata(x)
    ry = stats.rankdata(y)
    d = rx - ry
    d2 = d ** 2
    rho_spearman = 1 - (6 * np.sum(d2)) / (n * (n**2 - 1))
    
    df_corr = pd.DataFrame({
        "X": x, "Y": y, "X²": x**2, "Y²": y**2, "XY": x*y,
        "Rank_X": rx, "Rank_Y": ry, "D": d, "D²": d2
    })
    return {
        "df": df_corr, "N": n, "mean_x": mean_x, "mean_y": mean_y,
        "pearson_r": r_pearson, "p_value": p_val,
        "spearman_rho": rho_spearman, "sum_d2": np.sum(d2),
        "byx": byx, "bxy": bxy,
        "eq_y_on_x": f"Y - {mean_y:.2f} = {byx:.4f}(X - {mean_x:.2f})  =>  Y = {mean_y - byx*mean_x:.4f} + {byx:.4f}X",
        "eq_x_on_y": f"X - {mean_x:.2f} = {bxy:.4f}(Y - {mean_y:.2f})  =>  X = {mean_x - bxy*mean_y:.4f} + {bxy:.4f}Y"
    }

def index_numbers_analysis(df):
    """Simple Aggregative, Laspeyres, Paasche, aur Fisher's Ideal Index"""
    df = df.copy()
    df["P0Q0"] = df["Base_Price (P0)"] * df["Base_Qty (Q0)"]
    df["P1Q0"] = df["Curr_Price (P1)"] * df["Base_Qty (Q0)"]
    df["P0Q1"] = df["Base_Price (P0)"] * df["Curr_Qty (Q1)"]
    df["P1Q1"] = df["Curr_Price (P1)"] * df["Curr_Qty (Q1)"]
    df["Price_Rel (R)"] = (df["Curr_Price (P1)"] / df["Base_Price (P0)"]) * 100
    
    simple_agg = (df["Curr_Price (P1)"].sum() / df["Base_Price (P0)"].sum()) * 100
    avg_rel = df["Price_Rel (R)"].mean()
    laspeyres = (df["P1Q0"].sum() / df["P0Q0"].sum()) * 100
    paasche = (df["P1Q1"].sum() / df["P0Q1"].sum()) * 100
    fisher = np.sqrt(laspeyres * paasche)
    
    return {
        "table": df, "Simple_Agg": simple_agg, "Avg_Rel": avg_rel,
        "Laspeyres": laspeyres, "Paasche": paasche, "Fisher": fisher
    }

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm
from scipy import stats
from scipy.stats import anderson
from scipy.stats import shapiro


st.title("Descriptive Statistics Calculator")

uploaded_files = st.file_uploader(
    "Upload Excel or CSV File",
    type=["xlsx", "csv"],
    accept_multiple_files=True
)

for uploaded_file in uploaded_files:


    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.dataframe(df)
    
    

    if "s.no" in df.columns: 
        df = df.drop(columns=["s.no"])    

    numeric_df = df.select_dtypes(include='number')
    

    selected_columns = st.multiselect(
    "Select Columns",
    df.columns,
    default=df.columns
    )

    filtered_df = df[selected_columns]

    st.dataframe(filtered_df)

    numeric_df = filtered_df.select_dtypes(include='number')

    stats_table = pd.DataFrame({
        "Mean": numeric_df.mean(),
        "Median": numeric_df.median(),
        "Mode": numeric_df.mode().iloc[0],
        "Minimum": numeric_df.min(),
        "Maximum": numeric_df.max(),
        "Range": numeric_df.max() - numeric_df.min(),
        "Standard Deviation": numeric_df.std(),
        "Sample Variance": numeric_df.var(),
        "Kurtosis": numeric_df.kurt(),
        "Skewness": numeric_df.skew(),
        "Sum": numeric_df.sum(),
        "Count": numeric_df.count(),
        "Standard Error": numeric_df.std() / (numeric_df.count() **.5),
        "Margin of Error": 1.96 * (numeric_df.std() / (numeric_df.count() ** 0.5)),
        "First Quartile Q1": numeric_df.quantile(.25),
        "Third Quartile Q3": numeric_df.quantile(.75),
        "Inter Quartile Range IQR": (numeric_df.quantile(.75) - numeric_df.quantile(.25)),
        "95% CI of Mean Lower": numeric_df.mean() - (1.96 * (numeric_df.std() / (numeric_df.count() ** 0.5))),
        "95% CI of Mean Upper": numeric_df.mean() + (1.96 * (numeric_df.std() / (numeric_df.count() ** 0.5))),
        })

    stats_table = stats_table.T
    stats_table.index.name = "Descriptive Statistics"

    st.write("## Descriptive Statistics")
    st.write(stats_table)

    
    stats_table1 = pd.DataFrame({
        "Q1": numeric_df.quantile(.25),
        "Minimum": numeric_df.min(),
        "Average": (numeric_df.sum() /(numeric_df.count())),
        "Maximum": numeric_df.max(),
        "Q3": numeric_df.quantile(.75), 

    })

    stats_table1 = stats_table1.T
    stats_table1.index.name = "Statistic"
    
    st.write("##  statistic")
    st.dataframe(stats_table1)


    st.write("## Box Plot")

    fig, ax = plt.subplots()

    ax.boxplot(numeric_df.values)
    ax.set_xticklabels(numeric_df.columns)

    st.pyplot(fig)
    st.write("## Histogram with Normal Curve")

    column = st.selectbox(
    "Select Column",
    numeric_df.columns
)

    data = numeric_df[column].dropna()

    mean = np.mean(data)
    std = np.std(data)

    fig1, ax = plt.subplots()

    ax.hist(
        data,
        bins=len(set(data)),
        density=True,
        edgecolor='black'
    )

    xmin, xmax = ax.get_xlim()

    x = np.linspace(xmin, xmax, 100)

    normal_curve = norm.pdf(x, mean, std)

    ax.plot(
        x,
        normal_curve,
        linewidth=2
    )

    ax.set_title(f"Histogram and Normal Curve of {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Density")

    st.pyplot(fig1)

    skew_value = data.skew()

    st.write("## Skewness Value:", round(skew_value, 5))

    if skew_value > 0:
        st.write("Data is Positively Skewed (Right Skewed)")
    elif skew_value < 0:
        st.write("Data is Negatively Skewed (Left Skewed)")
    else:
        st.write("Data is Approximately Symmetric")

    st.write("## Normality Plot")

    column = st.selectbox(
        "Select Column for Normality Plot",
        numeric_df.columns
    )

    data = numeric_df[column].dropna()

    fig, ax = plt.subplots()

    stats.probplot(
        data,
        dist="norm",
        plot=ax
    )

    ax.set_title(f"Normality Plot of {column}")

    st.pyplot(fig)


    st.write("## Anderson-Darling Normality Test")

    column = st.selectbox(
        "Select Column for AD Test",
        numeric_df.columns
    )

    data = numeric_df[column].dropna()

    result = anderson(data)

    st.write("AD Statistic:", round(result.statistic, 4))

    st.write("Critical Values")
    for cv, sl in zip(result.critical_values, result.significance_level):
        st.write(f"{sl}% : {cv}")

    
    st.write("## Correlation Matrix")

    correlation_table = numeric_df.corr()

    st.dataframe(correlation_table)




    st.write("## Graphical Summary")

    column = st.selectbox(
        "Select Column for Graphical Summary",
        numeric_df.columns
    )

    data = numeric_df[column].dropna()

    mean = data.mean()
    median = data.median()
    std = data.std()
    variance = data.var()
    skewness = data.skew()
    kurtosis = data.kurt()
    n = len(data)

    q1 = data.quantile(0.25)
    q3 = data.quantile(0.75)

    minimum = data.min()
    maximum = data.max()

    margin_error = 1.96 * (std / np.sqrt(n))
    ci_lower = mean - margin_error
    ci_upper = mean + margin_error
    ci_lower1 = median - margin_error
    ci_upper1 = median + margin_error
    ci_lower2 = std - margin_error
    ci_upper2 = std + margin_error

    ad_result = anderson(data)

    shapiro_stat, p_value = shapiro(data)

    fig = plt.figure(figsize=(16,12))

    gs = fig.add_gridspec(
        3,
        2,
        width_ratios=[10,2],
        height_ratios=[3,1,1]
    )

    ax1 = fig.add_subplot(gs[0,0])

    ax1.hist(
        data,
        bins=len(set(data)),
        density=True,
        edgecolor='black'
    )

    x = np.linspace(data.min(), data.max(), 100)

    ax1.plot(
        x,
        norm.pdf(x, mean, std),
        linewidth=2
    )

    ax1.set_title(
        f"Graphical Summary - {column}",
        fontsize=24,
        fontweight="bold",
        pad = 15
    )

    plt.subplots_adjust(top=0.90)

    ax2 = fig.add_subplot(gs[1,0])

    ax2.boxplot(
        data,
        vert=False
    )

    ax2.set_title("")
    
    ax3 = fig.add_subplot(gs[2,0])

    ax3.errorbar(
        mean,
        1,
        xerr=margin_error,
        fmt='o',
        capsize=5
    )

    median_margin = 1.57 * (std / np.sqrt(n))

    ax3.errorbar(
        median,
        0,
        xerr=median_margin,
        fmt='o',
        capsize=5
    )

    ax3.set_yticks([0,1])
    ax3.set_yticklabels(["Median","Mean"])

    ax3.set_title("95% Confidence Intervals")

# Statistics Panel
    ax4 = fig.add_subplot(gs[:,1])

    ax4.axis('off')

    summary_text = f"""
    Anderson-darling Normality Test
    A-Squared: {ad_result.statistic:.4f}
    P-Value < {p_value:.4f}

    Mean : {mean:.4f}
    Std Dev : {std:.4f}
    Variance : {variance:.4f}
    Skewness : {skewness:.4f}
    Kurtosis : {kurtosis:.4f}
    N : {n}

    Minimum : {minimum:.4f}
    Q1 : {q1:.4f}
    Median : {median:.4f}
    Q3 : {q3:.4f}
    Maximum : {maximum:.4f}

    95% Confidence Interval for Mean
        {ci_lower:.4f}        {ci_upper:.4f}
    95% Confidence Interval for Median
        {ci_lower1:.4f}        {ci_upper1:.4f}
    95% Confidence Interval for StDev
        {ci_lower2:.4f}         {ci_upper2:.4f}     
    """

    ax4.text(
        0,
        1,
        summary_text,
        fontsize=24,
        verticalalignment='top'
    )

    plt.subplots_adjust(
        left=0.05,
        right=0.97,
        top=0.92,
        bottom=0.08,
        wspace=0.25,
        hspace=0.5
    )

    st.pyplot(fig)

    st.write("## Process Capability Analysis")

    column = st.selectbox(
        "Select Column",
        numeric_df.columns,
        key="process_capability"
    )

    data = numeric_df[column].dropna()

    LSL = st.number_input(
        "Lower Specification Limit (LSL)",
        value=float(data.min()),
        key="lsl"
    )

    USL = st.number_input(
        "Upper Specification Limit (USL)",
        value=float(data.max()),
        key="usl"
    )

    data = numeric_df[column].dropna().reset_index(drop=True)

    subgroup_size = st.number_input(
        "Subgroup Size",
        min_value=2,
        max_value=10,
        value=5,
        key="subgroup_size"
    )

    groups = [
        data.iloc[i:i+subgroup_size]
        for i in range(0, len(data), subgroup_size)
    ]

    groups = [
        g for g in groups
        if len(g) == subgroup_size
    ]

    n = len(data)

    mean = data.mean()

    overall_std = data.std(ddof=1)

    ranges = [
        g.max() - g.min()
        for g in groups
    ]

    r_bar = np.mean(ranges)

    d2_table = {
        2: 1.128,
        3: 1.693,
        4: 2.059,
        5: 2.326,
        6: 2.534,
        7: 2.704,
        8: 2.847,
        9: 2.970,
        10: 3.078
    }

    d2 = d2_table[subgroup_size]

    std = r_bar / d2

    Cp = (USL - LSL) / (6 * std)
    CPL = (mean - LSL) / (3 * std)
    CPU = (USL - mean) / (3 * std)
    Cpk = min(CPL, CPU)
    Pp = (USL - LSL) / (6 * overall_std)
    PPL = (mean - LSL) / (3 * overall_std)
    PPU = (USL - mean) / (3 * overall_std)
    Ppk = min(PPL, PPU)

    ppm_below = (data < LSL).sum() * 1000000 / n
    ppm_above = (data > USL).sum() * 1000000 / n
    ppm_total = ppm_below + ppm_above

    fig = plt.figure(figsize=(16,8))

    gs = fig.add_gridspec(
        2,
        3,
        width_ratios=[1.2,3,1.2],
        height_ratios=[4,1]
    )

    ax_left   = fig.add_subplot(gs[0,0])
    ax_hist   = fig.add_subplot(gs[0,1])
    ax_right  = fig.add_subplot(gs[0,2])

    ax_obs    = fig.add_subplot(gs[1,0])
    ax_within = fig.add_subplot(gs[1,1])
    ax_overall= fig.add_subplot(gs[1,2])


    ax_left.set_xticks([])
    ax_left.set_yticks([])

    process_text = f"""
    Process Data

    LSL          {LSL}
    USL          {USL}
    Sample Mean  {mean:.3f}
    Sample N     {n}
    StDev(Within) {std:.3f}
    StDev(Overall) {overall_std:.3f}
    """

    ax_left.text(
        0.05,
        0.95,
        process_text,
        va="top",
        fontsize=16
    )

    ax_hist.hist(
        data,
        bins=len(set(data)),
        density=True,
        color="lightgray",
        edgecolor="black"
    )

    x = np.linspace(
        min(data),
        max(data),
        500
    )


    ax_hist.text(
        LSL,
        ax_hist.get_ylim()[1]*0.95,
        "LSL",
        color="red",
        fontweight="bold"
    )

    ax_hist.text(
        USL,
        ax_hist.get_ylim()[1]*0.95,
        "USL",
        color="red",
        fontweight="bold"
    )

    ax_hist.plot(
        x,
        norm.pdf(x, mean, std),
        color="red",
        linewidth=2,
        label="Within"
    )

    ax_hist.plot(
        x,
        norm.pdf(x, mean, overall_std),
        color="black",
        linestyle="--",
        linewidth=2,
        label="Overall"
    )

    ax_hist.axvline(
        LSL,
        color="red",
        linestyle="--"
    )

    ax_hist.axvline(
        USL,
        color="red",
        linestyle="--"
    )

    capability_text = f"""
    Potential (Within)

    Cp   {Cp:.2f}
    CPL  {CPL:.2f}
    CPU  {CPU:.2f}
    Cpk  {Cpk:.2f}

    Overall

    Pp   {Pp:.2f}
    PPL  {PPL:.2f}
    PPU  {PPU:.2f}
    Ppk  {Ppk:.2f}
    """

    ax_right.text(
        0.05,
        0.95,
        capability_text,
        va="top",
        fontsize=16
    )

    ax_right.set_xticks([])
    ax_right.set_yticks([])

    ax_obs.text(
        0.05,
        0.9,
        f"""Observed Performance
        PPM < LSL : {ppm_below:.2f}
        PPM > USL : {ppm_above:.2f}
        PPM Total : {ppm_total:.2f}
        """,
        va="top",
        fontsize=16
    )

    ax_within.text(
        0.05,
        0.9,
        f"""Expected Within Performance

        Cp : {Cp:.2f}
        Cpk : {Cpk:.2f}
        """,
        va="top",
        fontsize=16
    )

    ax_overall.text(
        0.05,
        0.9,
        f"""Expected Overall Performance

        Pp : {Pp:.2f}
        Ppk : {Ppk:.2f}
        """,
        va="top",
        fontsize=16
    )

    for ax in [ax_obs, ax_within, ax_overall]:
        ax.set_xticks([])
        ax.set_yticks([])

    for ax in [
        ax_left,
        ax_right,
        ax_obs,
        ax_within,
        ax_overall
    ]:
        for spine in ax.spines.values():
            spine.set_visible(True)

    fig.suptitle(
        f"Process Capability of {column}",
        fontsize=22,
        fontweight="bold"
    )

    st.pyplot(fig)

    st.write("## X̄ Control Chart")

    xbar_column = st.selectbox(
        "Select Column for X̄ Chart",
        numeric_df.columns,
        key="xbar_chart"
    )

    subgroup_size = st.number_input(
        "Subgroup Size",
        min_value=2,
        max_value=10,
        value=5,
        key="xbar_subgroup"
    )

    data = numeric_df[xbar_column].dropna().reset_index(drop=True)

    groups = [
        data.iloc[i:i+subgroup_size]
        for i in range(0, len(data), subgroup_size)
    ]

    groups = [
        g for g in groups
        if len(g) == subgroup_size
    ]

    xbar_values = [g.mean() for g in groups]

    ranges = [g.max() - g.min() for g in groups]

    x_double_bar = np.mean(xbar_values)

    r_bar = np.mean(ranges)

    A2_table = {
        2: 1.880,
        3: 1.023,
        4: 0.729,
        5: 0.577,
        6: 0.483,
        7: 0.419,
        8: 0.373,
        9: 0.337,
        10: 0.308
    }

    A2 = A2_table[subgroup_size]

    UCL = x_double_bar + A2 * r_bar
    LCL = x_double_bar - A2 * r_bar


    fig, ax = plt.subplots(figsize=(10,5))

    for i, val in enumerate(xbar_values, start=1):

        if val > UCL or val < LCL:
            ax.plot(i, val, 'rs', markersize=8)
        else:
            ax.plot(i, val, 'ko')

    ax.plot(
        range(1, len(xbar_values)+1),
        xbar_values,
        color='black'
    )

    ax.axhline(
        UCL,
        color='red',
        label=f'UCL={UCL:.2f}'
    )

    ax.axhline(
        x_double_bar,
        color='green',
        label=f'X̄={x_double_bar:.2f}'
    )

    ax.axhline(
        LCL,
        color='red',
        label=f'LCL={LCL:.2f}'
    )

    ax.set_title("X̄ Control Chart")
    ax.set_xlabel("Subgroup")
    ax.set_ylabel("Sample Mean")
    ax.legend()

    st.pyplot(fig)

    st.write("## R Chart")

    r_column = st.selectbox(
        "Select Column for R Chart",
        numeric_df.columns,
        key="r_chart"
    )

    subgroup_size_r = st.number_input(
        "Subgroup Size for R Chart",
        min_value=2,
        max_value=10,
        value=5,
        key="r_subgroup"
    )

    data = numeric_df[r_column].dropna().reset_index(drop=True)

    groups = [
        data.iloc[i:i+subgroup_size_r]
        for i in range(0, len(data), subgroup_size_r)
    ]

    groups = [
        g for g in groups
        if len(g) == subgroup_size_r
    ]

    ranges = [
        g.max() - g.min()
        for g in groups
    ]

    R_bar = np.mean(ranges)

    D3_table = {
        2: 0.000,
        3: 0.000,
        4: 0.000,
        5: 0.000,
        6: 0.000,
        7: 0.076,
        8: 0.136,
        9: 0.184,
        10: 0.223
    }

    D4_table = {
        2: 3.267,
        3: 2.574,
        4: 2.282,
        5: 2.114,
        6: 2.004,
        7: 1.924,
        8: 1.864,
        9: 1.816,
        10: 1.777
    }

    D3 = D3_table[subgroup_size_r]
    D4 = D4_table[subgroup_size_r]

    UCL = D4 * R_bar
    LCL = D3 * R_bar

    fig, ax = plt.subplots(figsize=(10,5))

    for i, r in enumerate(ranges, start=1):

        if r > UCL or r < LCL:
            ax.plot(i, r, 'rs', markersize=8)
        else:
            ax.plot(i, r, 'ko')

    ax.plot(
        range(1, len(ranges)+1),
        ranges,
        color='black'
    )

    ax.axhline(
        UCL,
        color='red',
        label=f'UCL={UCL:.2f}'
    )

    ax.axhline(
        R_bar,
        color='green',
        label=f'R̄={R_bar:.2f}'
    )

    ax.axhline(
        LCL,
        color='red',
        label=f'LCL={LCL:.2f}'
    )

    ax.set_title("R Chart")
    ax.set_xlabel("Subgroup")
    ax.set_ylabel("Sample Range")
    ax.legend()

    st.pyplot(fig)

    st.write("## Last Subgroups Plot")

    column = st.selectbox(
        "Select Column",
        numeric_df.columns,
        key="subgroup_plot"
    )

    subgroup_size = st.number_input(
        "Subgroup Size",
        min_value=2,
        max_value=10,
        value=5,
        key="subgroup_plot_size"
    )

    data = numeric_df[column].dropna().reset_index(drop=True)

    groups = [
        data.iloc[i:i+subgroup_size]
        for i in range(0, len(data), subgroup_size)
    ]

    groups = [
        g for g in groups
        if len(g) == subgroup_size
    ]

    fig, ax = plt.subplots(figsize=(10,5))

    for i, g in enumerate(groups, start=1):

        x = [i] * len(g)

        ax.scatter(
            x,
            g,
            color="red"
        )

    ax.axhline(
        data.mean(),
        color="black"
    )

    ax.set_title(
        f"Last {len(groups)} Subgroups"
    )

    ax.set_xlabel("Sample")

    ax.set_ylabel("Value")

    st.pyplot(fig)











    
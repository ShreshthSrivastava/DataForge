# =====================================================================
# PROJECT: STRUCTURAL COST DEVIATION & STATISTICAL INFERENCE ENGINE
# =====================================================================
# Analytical Purpose: Evaluate population distribution dynamics, calculate
# confidence boundaries for user-metric telemetry, and implement rigorous
# statistical significance validation gates for infrastructure updates.
# =====================================================================

import statistics
import math

def analyze_population_distribution_dynamics(value_sample: list, operational_cost_floor: float):
    """
    Analyzes numerical sample vectors using Descriptive Statistics to measure skewness.
    """
    print("==================================================")
    print("   DESCRIPTIVE STATISTICAL PIPELINE: PHASE 1      ")
    print("==================================================\n")

    # 1. Measures of Central Tendency
    mean_val = statistics.mean(value_sample)
    median_val = statistics.median(value_sample)
    mode_val = statistics.mode(value_sample)

    # 2. Measures of Dispersion (Spread)
    variance_val = statistics.variance(value_sample)
    std_dev_val = statistics.stdev(value_sample)

    print("--- Sample Vector Analysis: Telemetry Metrics ---")
    print(f"Sample Size (n):             {len(value_sample)} data points")
    print(f"Sample Vector Mean:          ${mean_val:.2f}")
    print(f"Sample Vector Median:        ${median_val:.2f}")
    print(f"Sample Vector Mode:          ${mode_val:.2f}")
    print(f"Standard Deviation:          ±${std_dev_val:.2f}\n")

    print("--- Distribution Shape Realizations ---")
    if mean_val > median_val:
        print("Data Skew Profile: POSITIVE (Right-Skewed).")
        print("Analytical Insight: High-magnitude outliers are shifting the statistical mean upward.")
    elif mean_val < median_val:
        print("Data Skew Profile: NEGATIVE (Left-Skewed).")
        print("Analytical Insight: Low-magnitude outliers are shifting the statistical mean downward.")

    print(f"Baseline Operating Cost:     ${operational_cost_floor:.2f}")
    print("==================================================")


def calculate_macro_population_confidence(value_sample: list, baseline_cost: float):
    """
    Applies the Central Limit Theorem to construct Confidence Intervals over macro populations.
    """
    print("======================================================")
    print("  INFERENTIAL STATISTICAL ESTIMATION: PHASE 2        ")
    print("======================================================\n")

    # 1. Basic Sample Dimensions
    n = len(value_sample)
    sample_mean = statistics.mean(value_sample)
    sample_stdev = statistics.stdev(value_sample)

    # 2. Calculate the Standard Error (SE)
    standard_error = sample_stdev / math.sqrt(n)

    # 3. Calculate the Margin of Error for a 95% Confidence Interval
    z_score_95 = 1.96
    margin_of_error = z_score_95 * standard_error

    # 4. Define the Confidence Interval boundaries
    lower_bound = sample_mean - margin_of_error
    upper_bound = sample_mean + margin_of_error

    print("--- Inferential Projections: Global Target Population ---")
    print(f"Sample Set Volume (n):           {n}")
    print(f"Calculated Sample Mean:          ${sample_mean:.2f}")
    print(f"Calculated Standard Error:       ${standard_error:.2f}")
    print(f"Margin of Error (95% Conf):      ±${margin_of_error:.2f}\n")

    print("--- Calculated 95% Confidence Bounds ---")
    print(f"Statistical calculation indicates that the true global population mean")
    print(f"is bounded by the following lower and upper intervals:")
    print(f">>> ${lower_bound:.2f} and ${upper_bound:.2f} <<<\n")

    print("--- Risk Vector Evaluation ---")
    if lower_bound > baseline_cost:
        print("PROJECTION RISK PROFILE: STABLE.")
        print(f"Statistical lower bound (${lower_bound:.2f}) safely exceeds baseline overhead (${baseline_cost:.2f}).")
    else:
        print("PROJECTION RISK PROFILE: UNSTABLE.")
        print(f"Statistical lower bound (${lower_bound:.2f}) fails to secure baseline overhead (${baseline_cost:.2f}).")
    print("======================================================")


def evaluate_infrastructure_patch_significance(new_server_costs: list, historical_cost: float):
    """
    Executes a standard one-sample Z-test to validate infrastructure metric variations.
    """
    print("======================================================")
    print("   STATISTICAL HYPOTHESIS TESTING INTERFACE: PHASE 3 ")
    print("======================================================\n")

    # 1. Parameter Extraction
    n = len(new_server_costs)
    sample_mean = statistics.mean(new_server_costs)
    sample_stdev = statistics.stdev(new_server_costs)

    # 2. Compute Z-Statistic against baseline population parameter
    standard_error = sample_stdev / math.sqrt(n)
    z_score = (sample_mean - historical_cost) / standard_error

    # 3. Establish One-Tailed Critical Boundaries (Alpha = 0.05)
    critical_z_value = -1.645

    print("--- Mathematical Parameter Analytics ---")
    print(f"Historical Population Mean:      ${historical_cost:.2f}")
    print(f"Experimental Sample Mean:        ${sample_mean:.2f}")
    print(f"Calculated Z-Test Statistic:     {z_score:.2f}")
    print(f"Critical Boundary (Alpha 5%):    {critical_z_value}\n")

    print("--- Pipeline Execution Conclusion ---")
    if z_score < critical_z_value:
        print("DECISION: REJECT THE NULL HYPOTHESIS (H0).")
        print("Data Insight: Structural optimization is verified as statistically significant.")
        print("The operational baseline can be formally revised downward.")
    else:
        print("DECISION: FAIL TO REJECT THE NULL HYPOTHESIS (H0).")
        print("Data Insight: Observed variation does not meet significance; attributes to random stochastic noise.")
        print("Maintain global baseline parameters at original margins.")
    print("======================================================")


# --- ORCHESTRATION PIPELINE ---
if __name__ == "__main__":
    # Baseline vector sets
    initial_metric_sample = [15, 15, 15, 20, 20, 20, 20, 20, 25, 25, 25, 30, 30, 40, 50, 120, 150, 200]
    macro_simulated_sample = [20, 25, 18, 22, 24, 20, 25, 30, 15, 19] * 10
    experimental_patch_metrics = [17.50, 18.20, 16.90, 17.80, 18.50, 17.10, 18.00, 17.60, 18.10, 17.90] * 5

    # Target cost constants
    baseline_threshold = 18.50

    # Sequentially execute pipeline phases
    analyze_population_distribution_dynamics(value_sample=initial_metric_sample, operational_cost_floor=baseline_threshold)
    calculate_macro_population_confidence(value_sample=macro_simulated_sample, baseline_cost=baseline_threshold)
    evaluate_infrastructure_patch_significance(new_server_costs=experimental_patch_metrics, historical_cost=baseline_threshold)


# =====================================================================
# OVERALL ARTIFACT ANALYSIS SUMMARY: SYSTEM COMPUTE PIPELINE
# =====================================================================
# This data engine exhibits an end-to-end mathematical workflow validating
# systems engineering architecture.
#
# 1. Descriptive Phase (Phase 1): Evaluated data skew profiles to discover multi-modal
#    population distributions, proving the optimization requirement for tiered systemic structures.
#
# 2. Inferential Phase (Phase 2): Modeled population projections using localized
#    sample dimensions to secure systemic stability using 95% Confidence Boundaries.
#
# 3. Inference Testing Phase (Phase 3): Configured a directional Z-Test to isolate true
#    system optimizations from natural, transient runtime variance.
# =====================================================================

# Structural Optimization & Statistical Trade-offs

# 1. How do we accommodate high-value outlier segments without diluting baseline systems?
#
# The Strategy: We avoid deploying uniform structural standards based entirely on raw sample means. Instead,
# a multi-tiered environment is decoupled. The baseline configuration targets the data matrix median to capture
# maximum population mass efficiently, while isolated high-resource capabilities are abstracted to an advanced
# layer to isolate structural resource optimization.

# 2. Projections confirm a 95% confidence threshold for system margin viability. How do we accommodate
# the remaining 5% risk distribution bounds?
#
# The Strategy: A structural fail-safe layer is integrated. If real-world variance lands outside predicted
# operational intervals, dynamic rate parameters trigger automatically, restricting intense compute processes
# to artificially force resource costs down until a normal data equilibrium re-establishes.

# 3. An experimental patch updates metrics by a narrow marginal delta. If statistical evaluation maps this
# variation to stochastic noise, what is the architectural directive?
#
# The Strategy: Absolute rejection. Minor metric variances that fail to cross alpha thresholds represent
# environmental fluctuations rather than permanent optimizations. Scaling unverified codebase modifications to
# global distributions introduces system instability risk without mathematically proven returns. The patch is
# discarded, and engineering resources pivot back to high-impact system vectors.
"""
Dynamic Workload Router & Token Cost Estimator
Purpose: Log and route arbitrary incoming string buffers to optimal backend layers
based on token-length thresholds to minimize compute overhead and run-time spending.
"""

# Master registry mapping available layers to operational costs and structural roles
model_registry = {
    "gemini-3.1-flash-lite": {
        "cost_per_1k": 0.00025,
        "function": "Low-latency processing. Optimized for short-string validation."
    },
    "gemini-3.5-flash": {
        "cost_per_1k": 0.00150,
        "function": "Standard execution layer. Balanced handling for multi-turn steps."
    },
    "gemini-3.1-pro": {
        "cost_per_1k": 0.00700,
        "function": "Deep execution layer. High-complexity computational workloads."
    }
}

def evaluate_workload_routing(payload_text):
    """Parses sequence character lengths to return the optimal handling layer."""
    payload_length = len(payload_text)

    # Core logic matrix based on structural payload boundaries
    if payload_length < 20:
        return "gemini-3.1-flash-lite"
    elif payload_length <= 100:
        return "gemini-3.5-flash"
    else:
        return "gemini-3.1-pro"

# =====================================================================
# METRIC RUNTIME LOGS
# =====================================================================
session_total_queries = 0
runtime_optimized_spend = 0.0
runtime_baseline_spend = 0.0  # Control index tracking unoptimized architecture logs

# =====================================================================
# PIPELINE EXECUTION ENGINE
# =====================================================================

print("--- Dynamic Workload Router Engine Active ---")
print("Input 'quit' to terminate the local execution runtime.\n")

while True:
    raw_input_buffer = input("Enter execution string payload: ")

    if raw_input_buffer.strip().lower() == "quit":
        print("\n" + "=" * 50)
        print("SYSTEM DEBRIEF: PROCESS TERMINATED CLEANLY")
        print(f"Total Transactions Processed: {session_total_queries}")
        print(f"Optimized Runtime Cost:      ${runtime_optimized_spend:.5f}")
        print(f"Unoptimized Baseline Cost:   ${runtime_baseline_spend:.5f}")
        print(f"NET OVERHEAD REDUCTION:      ${(runtime_baseline_spend - runtime_optimized_spend):.5f}")
        print("=" * 50)
        break

    print(f"Parsing buffer sequence... ({len(raw_input_buffer)} characters mapped)")

    # Execute dynamic matrix evaluation
    target_layer = evaluate_workload_routing(raw_input_buffer)

    # Extract target metadata profiles
    allocated_cost = model_registry[target_layer]["cost_per_1k"]
    allocated_role = model_registry[target_layer]["function"]

    # Generate tracking control values
    unoptimized_reference_cost = model_registry["gemini-3.1-pro"]["cost_per_1k"]

    # --- Update Logging Accumulators ---
    session_total_queries += 1
    runtime_optimized_spend += allocated_cost
    runtime_baseline_spend += unoptimized_reference_cost

    # Calculate differential delta for current run loop
    current_delta_savings = unoptimized_reference_cost - allocated_cost

    # Terminal Log Summary
    print("-" * 50)
    print(f"ALLOCATION RESOLVED: Deploying target layer [{target_layer}]")
    print(f"System Role: {allocated_role}")
    print(f"Unit Cost Profile: ${allocated_cost:.5f} per 1k units")
    print(f"Differential Savings Delta: ${current_delta_savings:.5f}")
    print("-" * 50)

    # Runtime Log Output
    running_saved_total = runtime_baseline_spend - runtime_optimized_spend
    print(f"[LIVE LOGS] Transactions: {session_total_queries} | Total Cumulative Delta Saved: ${running_saved_total:.5f}")
    print("-" * 50 + "\n")
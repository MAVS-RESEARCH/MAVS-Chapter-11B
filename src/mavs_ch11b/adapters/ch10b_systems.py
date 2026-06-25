"""System identifiers inherited from Chapter 10B."""

CH10B_CONTROL_SYSTEMS = [
    "single_model",
    "mean_ensemble",
    "static_weighted_ensemble",
    "veto_mavs",
]

CH10B_REFERENCE_SYSTEM = "pure_mavs_gc"

CH10B_ALL_SYSTEMS = [
    *CH10B_CONTROL_SYSTEMS,
    CH10B_REFERENCE_SYSTEM,
]


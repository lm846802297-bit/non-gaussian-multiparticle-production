from __future__ import annotations
import json
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
INP = ROOT / "inputs"

cf4 = json.loads((RES / "cf4-k5-n6.json").read_text())
direct = json.loads((RES / "direct-k5-n6.json").read_text())
n7_direct = json.loads((INP / "direct-k5-n7.json").read_text())
n7_cf4 = json.loads((INP / "cf4-k5-n7.json").read_text())
n5 = json.loads((INP / "K5-N5-forward-fockmatch.json").read_text())
vector = json.loads((RES / "vector-bridge-dt0.05.json").read_text())

assert cf4["K"] == direct["K"] == 5
assert cf4["Nmax"] == direct["Nmax"] == 6
assert cf4["basis_dimension"] == direct["basis_dimension"] == 12376
assert n7_direct["K"] == n7_cf4["K"] == 5
assert n7_direct["Nmax"] == n7_cf4["Nmax"] == 7
assert n5["parameters"]["Kcut"] == 5 and n5["parameters"]["Nmax"] == 5
assert direct["events"] == n7_direct["events"]

labels = list(direct["components"])
assert len(labels) == 16 and set(labels) == set(n7_direct["components"])

mapping = {
    "F4c": ("F4c", None),
    "M33": ("M33", None),
    "connected_composite_source": ("connected_composite_source", None),
    "M31_j1": ("M31", "01"),
    "M31_j2": ("M31", "02"),
    "M31_j3": ("M31", "03"),
    "F2_kl_23": ("F2", "23"),
    "F2_kl_13": ("F2", "13"),
    "F2_kl_12": ("F2", "12"),
}

def as_complex(x):
    return complex(float(x[0]), float(x[1]))

def get_direct(comp, name):
    key, sub = mapping[name]
    if sub is None:
        return as_complex(comp[key])
    return as_complex(comp[key][sub])

def compare_tables(a, b, names):
    out = {}
    for name in names:
        errors = {}
        for label in labels:
            x = get_direct(a[label], name)
            y = get_direct(b[label], name)
            delta = abs(x - y)
            errors[label] = {
                "abs": delta,
                "reference_abs": abs(y),
                "relative": delta / max(abs(y), 1e-30),
            }
        out[name] = {
            "max_abs": max(v["abs"] for v in errors.values()),
            "max_relative": max(v["relative"] for v in errors.values()),
            "by_branch": errors,
        }
    return out

def cf4_direct_compare(run, direct_components):
    out = {}
    for name, (key, sub) in mapping.items():
        errors = {}
        for label in labels:
            x = as_complex(run["central_observables"][label][name])
            if sub is None:
                y = as_complex(direct_components[label][key])
            else:
                y = as_complex(direct_components[label][key][sub])
            delta = abs(x - y)
            errors[label] = {
                "abs": delta,
                "reference_abs": abs(y),
                "relative": delta / max(abs(y), 1e-30),
            }
        out[name] = {
            "max_abs": max(v["abs"] for v in errors.values()),
            "max_relative": max(v["relative"] for v in errors.values()),
            "by_branch": errors,
        }
    return out

runs = {str(r["integrator_max_step"]): r for r in cf4["runs"]}
assert set(runs) == {"0.1", "0.05"}
cf4_vs_direct = {
    dt: cf4_direct_compare(run, direct["components"])
    for dt, run in runs.items()
}
step_refinement = {}
for name in mapping:
    errors = {}
    a = runs["0.1"]["central_observables"]
    b = runs["0.05"]["central_observables"]
    for label in labels:
        x = as_complex(a[label][name])
        y = as_complex(b[label][name])
        delta = abs(x-y)
        errors[label] = {"abs": delta, "reference_abs": abs(y), "relative": delta/max(abs(y),1e-30)}
    step_refinement[name] = {
        "max_abs": max(v["abs"] for v in errors.values()),
        "max_relative": max(v["relative"] for v in errors.values()),
        "by_branch": errors,
    }

n6_vs_n7 = compare_tables(direct["components"], n7_direct["components"], list(mapping))

n5n6 = {}
for name, oldkey in (("F4c", "F4c"), ("M33", "M33_projected"), ("connected_composite_source", "connected_source")):
    old = as_complex(n5[oldkey])
    new = as_complex(direct["components"]["++++"][name])
    n5n6[name] = {
        "N5_abs": abs(old),
        "N6_abs": abs(new),
        "absolute_change": abs(new-old),
        "relative_change_to_N6": abs(new-old)/max(abs(new),1e-30),
    }

cf4_identities = {}
for dt, run in runs.items():
    checks = run["central_checks"]
    cf4_identities[dt] = {
        "max_complementary_conjugation_abs": max(v for k,v in checks.items() if k.endswith("_complement")),
        "max_largest_time_abs": max(v for k,v in checks.items() if k.endswith("_largest_time")),
    }

direct_identities = {
    "max_conjugation_abs": max(v["max_conjugation_abs"] for v in direct["checks"].values()),
    "max_largest_time_abs": max(v["max_latest_time_abs"] for v in direct["checks"].values()),
    "zero_insertion_vacuum_norm_abs_error": direct["zero_insertion_vacuum_norm_abs_error"],
}

sd = {}
for dt, run in runs.items():
    sd[dt] = {
        "max_analytic_relative_residual": run["max_analytic_relative_residual"],
        "max_analytic_abs_residual": run["max_analytic_abs_residual"],
        "stencils": {
            str(row["h"]): {
                "max_SD_relative_residual": row["max_relative"],
                "max_fd_error_vs_analytic": row["max_fd_error"],
                "min_SD_scale": row["min_SD_scale"],
            }
            for row in run["rows"]
        },
    }

criteria = {
    "cf4_vs_direct_le_1e-3": all(v["max_relative"] <= 1e-3 for dt in cf4_vs_direct.values() for v in dt.values()),
    "cf4_step_refinement_le_1e-4": all(v["max_relative"] <= 1e-4 for v in step_refinement.values()),
    "cf4_ctp_identities_le_1e-12": all(v["max_complementary_conjugation_abs"] <= 1e-12 and v["max_largest_time_abs"] <= 1e-12 for v in cf4_identities.values()),
    "direct_ctp_identities_le_1e-12": direct_identities["max_conjugation_abs"] <= 1e-12 and direct_identities["max_largest_time_abs"] <= 1e-12 and direct_identities["zero_insertion_vacuum_norm_abs_error"] <= 1e-12,
    "single_vector_bridge_le_1e-12": vector["max_state_l2_error"] <= 1e-12 and vector["max_moment_abs_error"] <= 1e-12,
    "SD_relative_residual_le_1e-3": max(max(v["max_analytic_relative_residual"], max(w["max_SD_relative_residual"] for w in v["stencils"].values())) for v in sd.values()) <= 1e-3,
}

fock_criteria = {
    "N5_to_N6_plusplus_le_1e-3": all(v["relative_change_to_N6"] <= 1e-3 for v in n5n6.values()),
    "N6_to_N7_all16_le_1e-3": all(n6_vs_n7[k]["max_relative"] <= 1e-3 for k in ("F4c", "M33", "connected_composite_source")),
}
fock_criteria["stable_at_1e-3"] = all(fock_criteria.values())

out = {
    "run_id": "phase7-k5-n6-fock-convergence-20261205",
    "K": 5,
    "Nmax": 6,
    "basis_dimension": 12376,
    "parameters": {"m":1.0,"L":20.0,"lambda0":0.1,"T":1.0,"events":direct["events"],"rtol":direct["rtol"],"atol":direct["atol"],"max_step":direct["max_step"]},
    "CF4_vs_independent_DOP853": cf4_vs_direct,
    "CF4_dt_refinement": step_refinement,
    "N6_vs_N7_DOP853": n6_vs_n7,
    "N5_vs_N6_all_forward_plusplus": n5n6,
    "CF4_CTP_identities": cf4_identities,
    "independent_DOP853_CTP_identities": direct_identities,
    "single_vector_bridge": {"max_state_l2_error": vector["max_state_l2_error"], "max_moment_abs_error": vector["max_moment_abs_error"], "propagation_calls": vector["propagation_calls"]},
    "Schwinger_Dyson_residuals": sd,
    "numerical_acceptance": criteria,
    "Fock_convergence": {**fock_criteria, "classification": "stable_at_1e-3" if fock_criteria["stable_at_1e-3"] else "not_yet_stable_at_1e-3"},
    "provenance": {
        "CF4_source_sha256": cf4["native_source_sha256"],
        "vector_bridge_source_sha256": vector["source_sha256"],
        "direct_runner_sha256": direct["runner_sha256"],
        "operator_git_blob": direct["operator_git_blob"],
        "operator_sha256": direct["operator_sha256"],
        "N7_direct_runner_sha256": n7_direct["runner_sha256"],
        "N7_operator_git_blob": n7_direct["operator_git_blob"],
        "N7_operator_sha256": n7_direct["operator_sha256"],
    },
}
(RES / "n6-acceptance-analysis.json").write_text(json.dumps(out, indent=2, sort_keys=True, allow_nan=False)+"\n")
print(json.dumps({
    "criteria": criteria,
    "fock_convergence": out["Fock_convergence"],
    "single_vector_bridge": out["single_vector_bridge"],
    "cf4_vs_direct_max_rel": {dt:{k:v["max_relative"] for k,v in vals.items()} for dt,vals in cf4_vs_direct.items()},
    "cf4_step_refinement_max_rel": {k:v["max_relative"] for k,v in step_refinement.items()},
    "N6_vs_N7_max_rel": {k:v["max_relative"] for k,v in n6_vs_n7.items()},
    "N5_vs_N6": n5n6,
    "SD": sd,
}, indent=2, sort_keys=True))
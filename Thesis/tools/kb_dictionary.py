"""Generate the abstraction dictionary of Appendix A from the Mediator KB.

Usage (with the Mediator environment):
    python kb_dictionary.py <mediator_repo> <knowledge_base_dir> <out.tex>
"""
import json
import sys
import types
from pathlib import Path

ACRONYMS = {"WBC": "WBC", "PH": "pH", "E-GFR": "eGFR", "M-SHR": "M-SHR", "PLT": "platelet",
            "SGLT2": "SGLT2", "IV": "IV", "PO": "oral", "SC": "SC", "K-BINDER": "potassium binder",
            "XRAY": "X-ray", "BITZUA": "administration"}
NAMES = {
    "CREATININE_REL_SERUM_MEASURE": "creatinine / baseline ratio",
    "CREATININE_RISE_SERUM_MEASURE": "creatinine rise from baseline (mg/dL)",
    "STEADY_GLUCOSE_MEASURE_HIGH": r"two consecutive glucose readings $\ge 180$ within 24\,h",
    "STEADY_GLUCOSE_MEASURE_LOW": r"two consecutive glucose readings $\le 70$ within 24\,h",
    "CREATININE_SERUM_MEASURE": "serum creatinine",
    "NORMAL_GLUCOSE_IND": "a return to normal glucose",
    "LOW_GLUCOSE_IND": "a transition to low glucose",
    "HIGH_GLUCOSE_IND": "a transition to high glucose",
    "KIDNEY_COMPLICATION": "a coded kidney complication (Kineret only)",
    "HYPERGLYCEMIA_EVENT": "a hyperglycemia event",
    "HYPOGLYCEMIA_EVENT": "a hypoglycemia event",
    "ANTIDIABETIC_HOSPITAL_BITZUA": "in-hospital administration of an antidiabetic agent with high hypoglycemia risk",
    "ANTIDIABETIC_HOME_BITZUA": "a home antidiabetic agent with high hypoglycemia risk",
    "BASAL_HOME_BITZUA": "home basal insulin",
    "METFORMIN_HOME_BITZUA": "home metformin",
    "SGLT2_HOME_BITZUA": "a home SGLT2 inhibitor",
    "BASAL_BITZUA": "basal insulin dose",
    "BOLUS_BITZUA": "a bolus insulin dose",
    "INSULIN_BITZUA": "IV insulin dose",
}
UNITS = {
    "GLUCOSE_MEASURE": "mg/dL", "CREATININE_SERUM_MEASURE": "mg/dL", "ALBUMIN_MEASURE": "g/dL",
    "ASPARATE-AMINOTRANSFERASE_MEASURE": "U/L", "CREATINE-KINASE_MEASURE": "U/L",
    "BICARBONATE_MEASURE": "mmol/L", "BLOOD_PRESSURE_DIASTOLIC_MEASURE": "mmHg",
    "BLOOD_PRESSURE_SYSTOLIC_MEASURE": "mmHg", "BODY_TEMPERATURE_MEASURE": r"$^\circ$C",
    "HEART_RATE_MEASURE": "bpm", "HEMATOCRIT_MEASURE": r"\%", "HEMOGLOBIN_MEASURE": "g/dL",
    "INFECTION_WBC_MEASURE": r"$10^3/\mu$L", "NEUTROPHILS_MEASURE": r"$10^3/\mu$L",
    "PLT_MEASURE": r"$10^3/\mu$L", "KETONES_SERUM_MEASURE": "mg/dL", "POTASSIUM_MEASURE": "mmol/L",
    "SODIUM_MEASURE": "mmol/L", "TROPONIN_MEASURE": "ng/L", "UREA_MEASURE": "mg/dL",
    "E-GFR_MEASURE": r"mL/min/1.73\,m$^2$", "M-SHR_MEASURE": "glucose / baseline glucose",
    "BASAL_BITZUA": "units", "BOLUS_BITZUA": "units", "INSULIN_BITZUA": "units",
}
UPSTREAM = {"CARDIO-VASCULAR_DISORDER_EVENT", "HYPEROSMOLALITY_EVENT", "INFECTION_EVENT", "KETOACIDOSIS_EVENT"}
SELF_DESCRIBING = {"STEADY_GLUCOSE_MEASURE_HIGH", "STEADY_GLUCOSE_MEASURE_LOW"}
SUFFIXES = ("_STATE", "_TREND", "_EVENT", "_CONTEXT")


def human(name):
    if name in NAMES:
        return NAMES[name]
    for s in SUFFIXES:
        if name.endswith(s):
            name = name[: -len(s)]
    name = name.replace("_MEASURE", "")
    return " ".join(ACRONYMS.get(t, t.lower().replace("-", " ")) for t in name.split("_"))


def num(x):
    return f"{float(x):g}"


def tex(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")


def ident(name):
    return r"\texttt{" + tex(name).replace(r"\_", r"\_\allowbreak{}") + "}"


def hours(h):
    h = float(h)
    if h >= 24 * 3650:
        return "indefinitely"
    if h >= 24 and h % 24 == 0:
        return f"{int(h // 24)}\\,d"
    if 0 < h < 1:
        return f"{h * 3600:g}\\,s"
    return f"{h:g}\\,h"


def loads(v):
    return json.loads(v) if isinstance(v, str) and v else None


def unit(raw):
    return f" [{UNITS[raw]}]" if raw in UNITS else ""


def state_def(r):
    bands = []
    for rule in loads(r.Abstraction_Rules):
        rng = rule["constraints"]["0"]["rules"][0]
        lo, hi = rng.get("min", float("-inf")), rng.get("max", float("inf"))
        if bands and bands[-1][0] == rule["value"] and bands[-1][2] == lo:
            bands[-1][2] = hi
        else:
            bands.append([rule["value"], lo, hi])
    parts = []
    for label, lo, hi in bands:
        if lo == float("-inf"):
            rng = f"$<{num(hi)}$"
        elif hi == float("inf"):
            rng = f"$\\ge {num(lo)}$"
        else:
            rng = f"${num(lo)}$--${num(hi)}$"
        parts.append(f"{tex(label)} {rng}")
    persist = loads(r.Persistence)["good_after_hours"]
    return f"{'; '.join(parts)}{unit(r.Derived_From)}. Persists {hours(persist)}."


def trend_def(r):
    p = loads(r.Trend_Params)
    persist = loads(r.Persistence)["good_after_hours"]
    return (f"$\\pm{num(p['significant_variation'])}${unit(r.Derived_From)} over "
            f"{hours(p['time_steady_hours'])}; max gap {hours(persist)}.")


def cond(refs, ref, c):
    raw = refs[ref]
    name = human(raw)
    if raw in SELF_DESCRIBING:
        return name
    u = unit(raw) if raw in UNITS and UNITS[raw] != "units" else ""
    if c["type"] == "equal":
        return name if c["value"] == "True" else f"{name} = {tex(c['value'])}"
    if c["type"] == "min":
        return f"{name} $\\ge {num(c['value'])}${u}"
    if c["type"] == "max":
        return f"{name} $\\le {num(c['value'])}${u}"
    return f"{name} ${num(c['min'])}$--${num(c['max'])}$"


def rule_texts(r):
    refs = {d["ref"]: d["name"] for d in loads(r.Derived_From)}
    out = []
    for rule in loads(r.Abstraction_Rules):
        joiner = " or " if rule["operator"] == "or" else " and "
        body = joiner.join(cond(refs, ref, c) for ref, cs in rule["constraints"].items() for c in cs)
        out.append(body if rule["value"] == "True" else f"{tex(rule['value'])}: {body}")
    return out


def sentence(s):
    return s[0].upper() + s[1:] if s else s


def event_def(r):
    if r.TAK_Name in UPSTREAM:
        return r"Computed during data preparation (Appendix~\ref{app:outcomes-kineret}) and re-emitted as an event."
    return sentence("; ".join(rule_texts(r))) + "."


def context_def(r):
    rules = rule_texts(r)
    if r.TAK_Name == "MEAL_CONTEXT":
        rules = ["a meal (breakfast, lunch, dinner or night snack, each a separate value)"]
    text = sentence("; ".join(rules))
    spans = {(w["before_hours"], w["after_hours"]) for w in (loads(r.Context_Windows) or {}).values()}
    if len(spans) == 1:
        b, a = spans.pop()
        text += f"; from {hours(b)} before to {hours(a)} after" if b else f"; for {hours(a)} after"
    clippers = loads(r.Clippers)
    if clippers:
        text += "; ended early by " + ", ".join(human(c["name"]) for c in clippers)
    return text + "."


FAMILIES = [
    ("state", "States", "value bands, lower bound inclusive; how long a value persists after its last sample", state_def),
    ("trend", "Trends", "least-squares change over the look-back window that makes a sample increasing or decreasing (otherwise steady); largest gap between samples joined into one interval", trend_def),
    ("event", "Events", "the condition that emits the event at the time of the triggering record", event_def),
    ("context", "Contexts", "the triggering condition; the interval it opens around the trigger; what ends it early", context_def),
]


def main(mediator_root, kb_dir, out_path):
    sys.path.insert(0, mediator_root)
    from core.mediator import Mediator

    stub = types.SimpleNamespace(db_path=None)
    df = Mediator(knowledge_base_path=Path(kb_dir), data_access=stub).build_repository().export_metadata()
    col = r">{\raggedright\arraybackslash}p"
    lines = ["% GENERATED by tools/kb_dictionary.py from the Mediator knowledge base. Do not edit by hand.",
             r"{\small",
             rf"\begin{{longtable}}{{{col}{{0.34\textwidth}}{col}{{0.60\textwidth}}}}",
             r"\caption{Derived abstractions of the knowledge base and their definitions.}\label{tab:kb-dictionary}\\",
             r"\toprule Abstraction & Definition \\ \midrule \endfirsthead",
             r"\toprule Abstraction & Definition \\ \midrule \endhead",
             r"\bottomrule \endlastfoot"]
    for i, (fam, title, legend, fn) in enumerate(FAMILIES):
        sub = df[df.Family == fam].sort_values("TAK_Name")
        if i:
            lines.append(r"\midrule")
        lines.append(rf"\multicolumn{{2}}{{p{{0.96\textwidth}}}}{{\textbf{{{title}}} ({len(sub)}) --- \emph{{{legend}}}}} \\ \midrule")
        lines.extend(f"{ident(r.TAK_Name)} & {fn(r)} \\\\" for _, r in sub.iterrows())
    lines += [r"\end{longtable}", "}"]
    Path(out_path).write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])

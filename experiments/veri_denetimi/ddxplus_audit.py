"""DDXPlus veri denetimi. Ham dosyaları değiştirmez, model eğitmez."""
from pathlib import Path
from collections import Counter
import argparse
import ast
import csv
import hashlib
import io
import json
import math
import zipfile


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def digest(path, algorithm="md5"):
    h = hashlib.new(algorithm)
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def patients(raw, split):
    with zipfile.ZipFile(Path(raw) / f"release_{split}_patients.zip") as z:
        members = [n for n in z.namelist() if not n.endswith("/")]
        if len(members) != 1:
            raise ValueError("Arşivde tam bir hasta dosyası bekleniyor.")
        with z.open(members[0]) as f:
            yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig"))


def decode_token(token, evidences):
    """Bilinmeyen kod/değerleri sessizce geçirmez; varsayılanları korur."""
    parts = token.split("_@_", 1)
    code = parts[0]
    if code not in evidences:
        raise ValueError(f"Bilinmeyen bulgu: {code}")
    meta = evidences[code]
    kind = meta["data_type"]
    if kind == "B":
        if len(parts) != 1:
            raise ValueError(f"İkili bulguda beklenmeyen değer: {token}")
        value, answer = 1, "Yes / present"
    else:
        if kind not in ("C", "M") or len(parts) != 2:
            raise ValueError(f"Değer gerektiren bulgu: {token}")
        value = parts[1]
        possible = {str(v) for v in meta["possible-values"]}
        if value not in possible:
            raise ValueError(f"Geçersiz değer: {token}")
        answer = meta.get("value_meaning", {}).get(value, {}).get("en", value)
    is_default = str(value) == str(meta["default_value"])
    return {
        "token": token, "evidence_code": code, "value": value,
        "question_en": meta["question_en"], "answer_en": answer,
        "data_type": kind, "is_antecedent": meta["is_antecedent"],
        "is_default": is_default,
        "status": "default_not_positive" if is_default else "recorded_nondefault",
        "group_code": meta["code_question"],
    }


def write_csv(path, rows, columns=None):
    rows = list(rows)
    with Path(path).open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=columns or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def make_graph(patient_input, decoded, evidences, conditions):
    """Her hastaya aynı statik KG eklenir. Hasta tanısına erişim yoktur."""
    nodes = [{"id": "patient:train:0", "type": "patient",
              "age": int(patient_input["AGE"]), "sex": patient_input["SEX"]}]
    edges = []
    for code, meta in evidences.items():
        nodes.append({"id": f"evidence:{code}", "type": "antecedent" if meta["is_antecedent"] else "symptom",
                      "code": code, "question_en": meta["question_en"], "data_type": meta["data_type"]})
        if meta["code_question"] != code and meta["code_question"] in evidences:
            edges.append({"source": f"evidence:{code}", "target": f"evidence:{meta['code_question']}",
                          "relation": "detail_of", "source_file": "release_evidences.json"})
    for disease, meta in conditions.items():
        nodes.append({"id": f"disease:{disease}", "type": "disease", "name": disease})
        for field in ("symptoms", "antecedents"):
            for code in meta[field]:
                edges.append({"source": f"disease:{disease}", "target": f"evidence:{code}",
                              "relation": f"associated_{field}", "source_file": "release_conditions.english.v2.json"})
    for i, row in enumerate(decoded):
        oid = f"observation:{i}"
        nodes.append({"id": oid, "type": "observation", **row})
        edges.extend([
            {"source": "patient:train:0", "target": oid, "relation": "recorded_observation"},
            {"source": oid, "target": f"evidence:{row['evidence_code']}", "relation": "observation_of"},
        ])
    node_ids = {n["id"] for n in nodes}
    assert len(node_ids) == len(nodes)
    assert all(e["source"] in node_ids and e["target"] in node_ids for e in edges)
    assert not any(e["source"].startswith("patient:") and e["target"].startswith("disease:") for e in edges)
    return {"description": "Şema prototipi; henüz GraphSAGE tensör girdisi değildir.",
            "nodes": nodes, "edges": edges}


def run(raw, reference, output):
    raw, reference, output = Path(raw), Path(reference), Path(output)
    output.mkdir(parents=True, exist_ok=True)
    local_e = read_json(raw / "release_evidences.json")
    local_c = read_json(raw / "release_conditions.json")
    evidences = read_json(reference / "release_evidences.english.json")
    conditions = read_json(reference / "release_conditions.english.v2.json")
    manifest = read_json(reference / "english_v2_manifest.json")
    official = {f["name"]: f for f in manifest["files"]}
    assert local_e == evidences, "Yerel evidence içeriği resmi sürümden farklı."
    type_conflicts = []
    for disease, meta in conditions.items():
        assert disease == meta["cond-name-eng"]
        for field in ("symptoms", "antecedents"):
            assert set(meta[field]) <= set(evidences), (disease, field)
            for code in meta[field]:
                if evidences[code]["is_antecedent"] != (field == "antecedents"):
                    type_conflicts.append({"disease": disease, "field": field, "code": code,
                                           "evidence_is_antecedent": evidences[code]["is_antecedent"]})
    missing_groups = [{"code": code, "group_code": meta["code_question"]}
                      for code, meta in evidences.items() if meta["code_question"] not in evidences]
    for name, source in [("release_evidences.json", reference / "release_evidences.english.json"),
                         ("release_conditions.json", reference / "release_conditions.english.v2.json")]:
        assert digest(source) == official[name]["computed_md5"]
    local_keys = {k for c in local_c.values() for field in ("symptoms", "antecedents") for k in c[field]}
    checks = {}
    for file in official:
        checks[file] = {"local_md5": digest(raw / file), "official_md5": official[file]["computed_md5"]}
        checks[file]["byte_equal"] = checks[file]["local_md5"] == checks[file]["official_md5"]
    assert all(checks[f"release_{s}_patients.zip"]["byte_equal"] for s in ("train", "validate", "test"))
    summary = {
        "source": "https://figshare.com/articles/dataset/DDXPlus_Dataset_English_/22687585/2",
        "file_checks": checks,
        "local_evidences_semantically_equal": local_e == evidences,
        "local_conditions_semantically_equal": local_c == conditions,
        "local_unmatched_condition_codes": sorted(local_keys - set(evidences)),
        "official_unmatched_condition_codes": [],
        "official_type_conflicts": type_conflicts,
        "official_missing_group_references": missing_groups,
        "evidence_count": len(evidences), "condition_count": len(conditions),
        "data_types": dict(Counter(m["data_type"] for m in evidences.values())),
        "antecedent_count": sum(m["is_antecedent"] for m in evidences.values()),
        "scope": {"all_rows": "schema, pathology, age, sex, evidence tokens, initial evidence, duplicate tokens",
                  "first_20_per_split": "differential distribution structure, class names, finite scores and sums",
                  "not_done": ["cross-split duplicate patient search", "clinical correctness validation", "model training"]},
        "splits": {},
    }
    token_cache, token_counts, distributions = {}, Counter(), {}
    first = None
    sample_differential_errors = []
    for split in ("train", "validate", "test"):
        pathology_counts = Counter()
        errors = Counter()
        examples = {}
        total_tokens = 0
        default_tokens = 0
        age_min, age_max = math.inf, -math.inf
        sex_counts = Counter()
        n = 0
        for idx, row in enumerate(patients(raw, split)):
            n += 1
            if first is None:
                first = row.copy()
            try:
                assert set(row) == {"AGE", "SEX", "PATHOLOGY", "EVIDENCES", "INITIAL_EVIDENCE", "DIFFERENTIAL_DIAGNOSIS"}
                assert row["PATHOLOGY"] in conditions
                age = int(row["AGE"])
                assert age >= 0
                assert row["SEX"] in ("M", "F")
                age_min, age_max = min(age_min, age), max(age_max, age)
                sex_counts[row["SEX"]] += 1
                pathology_counts[row["PATHOLOGY"]] += 1
                tokens = ast.literal_eval(row["EVIDENCES"])
                assert isinstance(tokens, list) and all(isinstance(t, str) for t in tokens)
                assert len(tokens) == len(set(tokens)), "Tekrarlı token"
                assert row["INITIAL_EVIDENCE"] in {t.split("_@_", 1)[0] for t in tokens}
                for t in tokens:
                    if t not in token_cache:
                        token_cache[t] = decode_token(t, evidences)
                    total_tokens += 1
                    default_tokens += token_cache[t]["is_default"]
                    token_counts[t] += 1
                if idx < 20:
                    dd = ast.literal_eval(row["DIFFERENTIAL_DIAGNOSIS"])
                    valid = isinstance(dd, list) and len(dd) > 0
                    valid = valid and all(d in conditions and math.isfinite(float(p)) and 0 <= float(p) <= 1 for d, p in dd)
                    valid = valid and abs(sum(float(p) for _, p in dd) - 1) < 1e-5
                    if not valid:
                        sample_differential_errors.append([split, idx])
            except (AssertionError, ValueError, SyntaxError, TypeError, KeyError) as exc:
                key = f"{type(exc).__name__}: {exc}"
                errors[key] += 1
                examples.setdefault(key, idx)
            if n % 200000 == 0:
                print(f"{split}: {n:,} kayıt denetlendi", flush=True)
        distributions[split] = pathology_counts
        summary["splits"][split] = {
            "rows": n, "classes": len(pathology_counts), "age_min": age_min, "age_max": age_max,
            "sex_counts": dict(sex_counts), "tokens": total_tokens, "default_tokens": default_tokens,
            "errors": dict(errors), "first_error_row": examples}
        print(f"{split} tamamlandı: {n:,}, hata={sum(errors.values())}", flush=True)
    summary["sample_differential_errors"] = sample_differential_errors
    summary["unique_observed_tokens"] = len(token_cache)
    decoded = [decode_token(t, evidences) for t in ast.literal_eval(first["EVIDENCES"])]
    summary["first_patient"] = {
        "id": "train:0", "age": int(first["AGE"]), "sex": first["SEX"],
        "token_count": len(decoded), "unique_evidence_count": len({d["evidence_code"] for d in decoded}),
        "antecedent_tokens": sum(d["is_antecedent"] for d in decoded),
        "symptom_tokens": sum(not d["is_antecedent"] for d in decoded),
        "default_tokens": sum(d["is_default"] for d in decoded)}
    input_only = {k: first[k] for k in ("AGE", "SEX", "EVIDENCES", "INITIAL_EVIDENCE")}
    graph = make_graph(input_only, decoded, evidences, conditions)
    summary["graph"] = {"nodes": len(graph["nodes"]), "edges": len(graph["edges"]),
                        "node_types": dict(Counter(n["type"] for n in graph["nodes"])),
                        "edge_types": dict(Counter(e["relation"] for e in graph["edges"]))}
    write_json(output / "audit_summary.json", summary)
    write_json(output / "first_patient_input.json", input_only)
    write_json(output / "first_patient_target.DO_NOT_USE_AS_INPUT.json",
               {"id": "train:0", "PATHOLOGY": first["PATHOLOGY"],
                "DIFFERENTIAL_DIAGNOSIS": ast.literal_eval(first["DIFFERENTIAL_DIAGNOSIS"])})
    write_json(output / "first_patient_graph.json", graph)
    write_csv(output / "first_patient_decoded.csv", decoded)
    write_csv(output / "class_counts.csv",
              [{"pathology": d, **{s: distributions[s][d] for s in distributions},
                "total": sum(distributions[s][d] for s in distributions)} for d in sorted(conditions)])
    write_csv(output / "evidence_dictionary.csv",
              [{"code": k, "question_en": m["question_en"], "type": m["data_type"],
                "is_antecedent": m["is_antecedent"], "default_value": m["default_value"],
                "group_code": m["code_question"]} for k, m in evidences.items()])
    print(json.dumps({"first_patient": summary["first_patient"], "graph": summary["graph"]}, ensure_ascii=False, indent=2))
    return summary


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--raw", type=Path, required=True)
    p.add_argument("--reference", type=Path, default=Path(__file__).parent / "reference")
    p.add_argument("--output", type=Path, default=Path(__file__).parent / "outputs")
    args = p.parse_args()
    run(args.raw, args.reference, args.output)

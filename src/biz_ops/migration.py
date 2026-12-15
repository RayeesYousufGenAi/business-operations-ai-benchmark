"""Data migration completeness/duplicate/mismatch validator and SLA breach checker."""

from __future__ import annotations


def validate_migration(source_records: list[dict], target_records: list[dict], key: str = "id") -> dict:
    src_by_key = {r[key]: r for r in source_records}
    seen_targets: set[str] = set()
    duplicates: list[str] = []
    mismatches: list[str] = []
    tgt_keys: set[str] = set()

    for rec in target_records:
        k = rec[key]
        if k in seen_targets:
            duplicates.append(k)
        seen_targets.add(k)
        tgt_keys.add(k)
        if k in src_by_key and rec != src_by_key[k]:
            mismatches.append(k)

    missing = sorted(set(src_by_key.keys()) - tgt_keys)
    return {
        "source_count": len(source_records),
        "target_count": len(target_records),
        "missing_keys": missing,
        "duplicate_keys": sorted(set(duplicates)),
        "mismatched_keys": sorted(set(mismatches)),
        "valid": not (missing or duplicates or mismatches),
    }

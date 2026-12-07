import json
from datetime import datetime, timezone

from jsonschema import Draft202012Validator

from llm_extract_pilot import (
    AUDIT_OUTPUT,
    EVIDENCE_OUTPUT,
    MARKDOWN,
    RAW_RESPONSE,
    SCHEMA,
    build_payload,
    verify_and_enrich_records,
)


def main() -> int:
    lines = MARKDOWN.read_text(encoding="utf-8").splitlines()
    raw = json.loads(RAW_RESPONSE.read_text(encoding="utf-8"))
    content = raw["choices"][0]["message"].get("content") or ""
    model_output = json.loads(content)
    if set(model_output) != {"records"} or not isinstance(model_output["records"], list):
        raise ValueError("LLM output must contain only a records array")

    records = verify_and_enrich_records(model_output["records"], lines)
    model = raw.get("model") or "qwen3.7-plus"
    payload = build_payload(records, model=model, endpoint="saved raw response replay; no new API call")
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(payload)
    EVIDENCE_OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    audit = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": "saved raw response replay; no new API call",
        "model": model,
        "response_id": raw.get("id"),
        "finish_reason": raw.get("choices", [{}])[0].get("finish_reason"),
        "usage": raw.get("usage", {}),
        "record_count": len(records),
        "schema_valid": True,
        "all_quotes_verified": True,
        "quote_policy": "contiguous exact quote or ordered exact spans joined by ellipsis",
        "api_key_logged": False,
        "replayed_from_saved_response": True,
    }
    AUDIT_OUTPUT.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("LLM_REPLAY_OK")
    print("RECORDS", len(records))
    print("EVIDENCE", EVIDENCE_OUTPUT)
    print("AUDIT", AUDIT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

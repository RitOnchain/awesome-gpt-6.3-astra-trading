"""JSON schema for one trade signal (strict structured output). Shared by agent.py and examples."""

TRADE_SIGNAL = {
    "type": "object",
    "properties": {
        "symbol": {"type": "string"},
        "bias": {"type": "string", "enum": ["long", "short", "neutral"]},
        "setup": {"type": "string"},
        "entry": {"type": ["number", "null"]},
        "stop": {"type": ["number", "null"]},
        "targets": {"type": "array", "items": {"type": "number"}},
        "confidence_0_100": {"type": "integer"},
        "invalidation": {"type": "string"},
        "data_timestamp": {"type": "string"},
    },
    "required": ["symbol", "bias", "setup", "entry", "stop", "targets", "confidence_0_100", "invalidation", "data_timestamp"],
    "additionalProperties": False,
}

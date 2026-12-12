"""Compatibility for callers of the pre-0.3 demo helper."""
from .showcase import showcase_brief


def demo_brief(scenario_id, spec):
    return showcase_brief(scenario_id, spec["style_id"])

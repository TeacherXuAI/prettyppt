"""Template discovery and explicitly labelled sample decks."""
from copy import deepcopy

from .styles import CORE_STYLES, ALL_STYLES
from .scenarios import SCENARIOS
from .catalog import template_spec, resolve_style
from ..core.planner import get_theme, create_presentation
from ..data.showcase import showcase_brief


def list_scenarios():
    return deepcopy(list(SCENARIOS.values()))


def list_styles(only_core=False):
    styles = CORE_STYLES if only_core else ALL_STYLES
    return [dict(deepcopy(style), core=key in CORE_STYLES) for key, style in styles.items()]


def get_style_theme(style_id):
    return get_theme(resolve_style(style_id))


def get_template(scenario_id, style_id, *, mode=None, pages=None):
    """Return the same eight-page fictional example shown in the gallery."""
    spec = template_spec(scenario_id, style_id)
    return create_presentation(showcase_brief(scenario_id, spec["style_id"]), mode=mode, pages=pages)


def get_all_templates(only_core=True):
    return [get_template(sc, st) for sc in SCENARIOS for st in (CORE_STYLES if only_core else ALL_STYLES)]

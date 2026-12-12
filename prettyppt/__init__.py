"""
PrettyPPT: Universal AI-Agent Presentation Toolkit
26 styles, 10 scenarios, editable PowerPoint and standalone HTML.
"""

__version__ = "0.5.0"
__author__ = "PrettyPPT Team"

from prettyppt.core.models import Presentation, Slide, Theme
from prettyppt.core.generator import generate_html_deck, generate_pptx_deck
from prettyppt.templates.registry import list_scenarios, list_styles, get_template, get_all_templates

__all__ = [
    "Presentation",
    "Slide",
    "Theme",
    "generate_html_deck",
    "generate_pptx_deck",
    "list_scenarios",
    "list_styles",
    "get_template",
    "get_all_templates",
]

from prettyppt.core.planner import create_presentation
from prettyppt.templates.catalog import list_templates, template_spec
__all__ += ["create_presentation", "list_templates", "template_spec"]
from prettyppt.core.visual import generate_visual_pptx
__all__ += ["generate_visual_pptx"]
from prettyppt.core.contact import build_contact
from prettyppt.core.direction import DIRECTIONS, MEDIA, recommend
__all__ += ["build_contact", "DIRECTIONS", "MEDIA", "recommend"]

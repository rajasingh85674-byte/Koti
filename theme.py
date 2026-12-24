"""Single source of truth for Titan Matic / Tactical Neural Matrix UI tokens.

ADD-ONLY merge: the first block (COLORS, SPACING, BUTTON_STATES, ...) is the token set the app already uses. The second
block (THEME, HEALTH_COLORS, hex_to_rgba, button_style, candle_opacity, touch_target_dp) is the Titan Matic handoff
package, added without removing anything. Each BUTTON_STATES entry now holds both key sets: fill / text / border and
background / foreground / opacity. Where the two packages name the same key (border) the value in use by the app is kept.
"""
from pathlib import Path
from typing import Dict, Mapping, Tuple

from kivy.metrics import dp

ROOT_DIR = Path(__file__).resolve().parent
ASSET_DIR = ROOT_DIR / "assets"
DEVANAGARI_FONT = ASSET_DIR / "NotoSansDevanagari-Regular.ttf"

COLORS = {
    "background": "#0B0E14",
    "panel": "#121722",
    "panel_alt": "#171E2B",
    "border": "#293244",
    "border_strong": "#3C4A60",
    "text": "#E7ECF4",
    "muted": "#929DB0",
    "dim": "#626E82",
    "accent": "#55D6BE",
    "accent_dark": "#123C3A",
    "blue": "#71A7FF",
    "green": "#52D69A",
    "red": "#FF6878",
    "amber": "#F2BD5C",
    "white": "#FFFFFF",
}

SPACING = {
    "xs": dp(4),
    "sm": dp(8),
    "md": dp(12),
    "lg": dp(16),
    "xl": dp(22),
    "xxl": dp(28),
}

BUTTON_STATES = {
    "normal": {"fill": "#171E2B", "text": COLORS["text"], "border": COLORS["border"]},
    "active": {"fill": "#123C3A", "text": COLORS["accent"], "border": COLORS["accent"]},
    "pressed": {"fill": "#245C59", "text": COLORS["white"], "border": COLORS["accent"]},
    "disabled": {"fill": "#141923", "text": COLORS["dim"], "border": "#222A37"},
}

# handoff package: the same four states with its own key names (added to the same dicts, nothing replaced)
_HANDOFF_STATES = {
    "normal": {"background": "#121722", "foreground": "#f2f5fa", "opacity": "1.0"},
    "active": {"background": "#19375b", "foreground": "#ffffff", "opacity": "1.0"},
    "pressed": {"background": "#24528a", "foreground": "#ffffff", "opacity": "1.0"},
    "disabled": {"background": "#171c25", "foreground": "#788396", "opacity": "0.62"},
}
for _k, _v in _HANDOFF_STATES.items():
    BUTTON_STATES[_k].update(_v)

BORDER_WIDTH = dp(1)
CORNER_RADIUS = dp(10)
TOUCH_TARGET = dp(50)


def color(value, alpha=None):
    """Convert a #RRGGBB token to a Kivy RGBA tuple."""
    if isinstance(value, str):
        value = value.lstrip("#")
        rgb = tuple(int(value[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    else:
        rgb = tuple(value[:3])
    return rgb + (1.0 if alpha is None else float(alpha),)


def font_name():
    """Return the bundled Devanagari font path if available; otherwise Kivy default."""
    return str(DEVANAGARI_FONT) if DEVANAGARI_FONT.is_file() else "Roboto"


# --------------------------------------------------------------------------- #
# Handoff package additions (Titan Matic UI specification)
# --------------------------------------------------------------------------- #
Color = Tuple[float, float, float, float]

THEME: Dict[str, object] = {
    "background_hex": "#0b0e14",
    "panel_hex": "#121722",
    "border_hex": "#273142",
    "text_primary_hex": "#f2f5fa",
    "text_secondary_hex": "#a9b4c4",
    "accent_hex": "#4da3ff",
    "positive_hex": "#27c281",
    "negative_hex": "#ff5d68",
    "warning_hex": "#f0b44d",
    "disabled_hex": "#566173",
    "candle_unselected_opacity": 0.25,
    "min_touch_target_dp": 48,
}

HEALTH_COLORS: Dict[str, str] = {
    "NOT_CONFIGURED": "#788396",
    "OFFLINE": "#788396",
    "CONNECTING": "#f0b44d",
    "HEALTHY": "#27c281",
    "DEGRADED": "#f0b44d",
    "STALE": "#f0b44d",
    "ERROR": "#ff5d68",
}


def hex_to_rgba(value: str, alpha: float = 1.0) -> Color:
    """Convert #RRGGBB to Kivy's normalized RGBA tuple."""
    if not isinstance(value, str) or len(value) != 7 or not value.startswith("#"):
        raise ValueError("color must use #RRGGBB format")
    if not 0.0 <= alpha <= 1.0:
        raise ValueError("alpha must be between 0 and 1")
    try:
        rgb = tuple(int(value[i : i + 2], 16) / 255.0 for i in (1, 3, 5))
    except ValueError as exc:
        raise ValueError("color contains a non-hexadecimal value") from exc
    return (rgb[0], rgb[1], rgb[2], float(alpha))


def button_style(state: str) -> Mapping[str, str]:
    """Return a copy of the style mapping for a known button state."""
    try:
        return dict(BUTTON_STATES[state])
    except KeyError as exc:
        raise ValueError("state must be normal, active, pressed, or disabled") from exc


def candle_opacity(selected: bool) -> float:
    """Return the target candle alpha without changing app-wide opacity."""
    return 1.0 if selected else float(THEME["candle_unselected_opacity"])


def touch_target_dp() -> int:
    """Minimum interactive width/height to apply with Kivy dp()."""
    return int(THEME["min_touch_target_dp"])

from kivy.utils import get_color_from_hex

_DARK = {"ok": "#3DDC97", "danger": "#FF6B6B",
         "text": "#E6EAF2", "a1": "#7AA2FF"}
_as_hex = isinstance(P["text"], str)
P.update({k: v if _as_hex else get_color_from_hex(v)
          for k, v in _DARK.items()})

from kivy.utils import get_color_from_hex

_DARK = {"ok": "#3DDC97", "danger": "#FF6B6B",
         "text": "#E6EAF2", "a1": "#7AA2FF"}
_as_hex = isinstance(P["text"], str)
P.update({k: v if _as_hex else get_color_from_hex(v)
          for k, v in _DARK.items()})

from kivy.utils import get_color_from_hex

_DARK = {"ok": "#3DDC97", "danger": "#FF6B6B",
         "text": "#E6EAF2", "a1": "#7AA2FF"}
_as_hex = isinstance(P["text"], str)
P.update({k: v if _as_hex else get_color_from_hex(v)
          for k, v in _DARK.items()})

from kivy.utils import get_color_from_hex

_DARK = {"ok": "#3DDC97", "danger": "#FF6B6B",
         "text": "#E6EAF2", "a1": "#7AA2FF"}
_as_hex = isinstance(P["text"], str)
P.update({k: v if _as_hex else get_color_from_hex(v)
          for k, v in _DARK.items()})

from kivy.utils import get_color_from_hex

_DARK = {"ok": "#3DDC97", "danger": "#FF6B6B",
         "text": "#E6EAF2", "a1": "#7AA2FF"}
_as_hex = isinstance(P["text"], str)
P.update({k: v if _as_hex else get_color_from_hex(v)
          for k, v in _DARK.items()})

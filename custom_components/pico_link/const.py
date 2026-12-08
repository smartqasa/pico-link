from __future__ import annotations

DOMAIN = "pico_link"

# Lutron Caseta event type we listen to
PICO_EVENT_TYPE = "lutron_caseta_button_event"

# --------------------------------------------------------------------
# VALID PICO TYPES (explicitly configured or detected during setup)
# --------------------------------------------------------------------
VALID_PICO_TYPES = {
    "P2B",  # Paddle Pico
    "2B",  # Two-button on/off Pico
    "2BRL",  # Four-button raise/lower (no Stop)
    "3BRL",  # Five-button raise/lower
    "4B",  # Four-button scene Pico
    "4B2G",  # Four-button two-group Pico
}

PER_BUTTON_PICO_TYPES = frozenset({"4B", "4B2G"})
GROUP_LIGHT_FIELDS = ("group_1_light", "group_2_light")
GROUP_LIGHT_ON_PCT_FIELDS = ("group_1_light_on_pct", "group_2_light_on_pct")
TWO_GROUP_PICO_LEGACY_BUTTONS = {
    "button_1": "group_1_button_1",
    "button_2": "group_1_button_2",
    "button_3": "group_2_button_1",
    "button_4": "group_2_button_2",
}
TWO_GROUP_PICO_BUTTONS = frozenset(TWO_GROUP_PICO_LEGACY_BUTTONS.values())

# --------------------------------------------------------------------
# MAP LUTRON RAW EVENT TYPES → OUR CONFIG TYPE CODES
#
# These must match VALID_PICO_TYPES exactly, since the controller
# uses this mapping to detect the correct profile class.
# --------------------------------------------------------------------
PICO_TYPE_MAP = {
    "PaddleSwitchPico": "P2B",
    "Pico2Button": "2B",
    "Pico2ButtonRaiseLower": "2BRL",
    "Pico3ButtonRaiseLower": "3BRL",
    "Pico4ButtonScene": "4B",
    "Pico4Button2Group": "4B2G",
}

ON_OFF_PICO_TYPES = frozenset({"P2B", "2B"})

# --------------------------------------------------------------------
# BUTTONS EMITTED BY LUTRON CASETA
# (These are the normalized forms used throughout the controller.)
# --------------------------------------------------------------------
SUPPORTED_BUTTONS = [
    "button_1",
    "button_2",
    "button_3",
    "lower",
    "off",
    "on",
    "raise",
    "stop",
]

DOMAIN_ENTITY_FIELDS = {
    "cover": "covers",
    "fan": "fans",
    "light": "lights",
    "media_player": "media_players",
    "switch": "switches",
}

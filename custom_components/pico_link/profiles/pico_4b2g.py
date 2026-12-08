from __future__ import annotations

from .pico_4b import Pico4ButtonScene

_BUTTON_ASSIGNMENTS = {
    "group_1_button_1": ("group_1_light", True),
    "group_1_button_2": ("group_1_light", False),
    "group_2_button_1": ("group_2_light", True),
    "group_2_button_2": ("group_2_light", False),
}


class Pico4ButtonTwoGroup(Pico4ButtonScene):
    """Control each assigned light with its own On/Off pair."""

    def handle_press(self, button: str) -> None:
        if button in self._ctrl.conf.buttons:
            super().handle_press(button)
            return

        field, turn_on = _BUTTON_ASSIGNMENTS[button]
        light = getattr(self._ctrl.conf, field)
        if light is None:
            return

        self._ctrl.script_runner.interrupt()
        self._ctrl.create_task(
            self._ctrl.utils.call_service(
                "turn_on" if turn_on else "turn_off",
                {"brightness_pct": 100} if turn_on else {},
                domain="light",
                entity_id=light,
            ),
            f"4b2g-{button}",
        )

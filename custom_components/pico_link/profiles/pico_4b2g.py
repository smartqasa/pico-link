from __future__ import annotations

from .pico_4b import Pico4ButtonScene

_BUTTON_ASSIGNMENTS = {
    "group_1_button_1": ("group_1_light", "group_1_light_on_pct"),
    "group_1_button_2": ("group_1_light", None),
    "group_2_button_1": ("group_2_light", "group_2_light_on_pct"),
    "group_2_button_2": ("group_2_light", None),
}


class Pico4ButtonTwoGroup(Pico4ButtonScene):
    """Control each assigned light with its own On/Off pair."""

    def handle_press(self, button: str) -> None:
        if button in self._ctrl.conf.buttons:
            super().handle_press(button)
            return

        light_field, brightness_field = _BUTTON_ASSIGNMENTS[button]
        light = getattr(self._ctrl.conf, light_field)
        if light is None:
            return

        if brightness_field is None:
            service, data = "turn_off", {}
        else:
            service = "turn_on"
            data = {"brightness_pct": getattr(self._ctrl.conf, brightness_field)}

        self._ctrl.script_runner.interrupt()
        self._ctrl.create_task(
            self._ctrl.utils.call_service(
                service,
                data,
                domain="light",
                entity_id=light,
            ),
            f"4b2g-{button}",
        )

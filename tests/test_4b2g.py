"""Two-group Pico layouts through registry setup and the HA event bus."""

import pytest

from custom_components.pico_link.config import parse_pico_config

GROUP_BUTTONS = (
    "group_1_button_1",
    "group_1_button_2",
    "group_2_button_1",
    "group_2_button_2",
)
FLAT_BUTTONS = ("button_1", "button_2", "button_3", "button_4")


def scene_action(name):
    return [{"action": "scene.turn_on", "target": {"entity_id": f"scene.{name}"}}]


@pytest.mark.parametrize(
    "model",
    [
        "Pico4Button2Group",
        "PJ2-4B-GWH-L21 (Pico4Button)",
        "pj2-4b-gbl-l21p (Pico4Button)",
    ],
)
async def test_detect_two_group_models(hass, register_pico, model):
    device = register_pico(model=model)
    buttons = {button: scene_action(button) for button in GROUP_BUTTONS}
    conf = parse_pico_config(hass, {}, {"device_id": device.id, "buttons": buttons})

    assert conf.type == "4B2G"
    assert conf.buttons == buttons


@pytest.mark.parametrize(
    "model",
    [
        "Pico4Button",
        "Pico4ButtonZone",
        "Zone (Pico4Button)",
        "PJ2-4B-GWH-L31 (Pico4Button)",
        "PJ2-4B-GWH-L21PP (Pico4Button)",
        "PJ2-3BRL-GWH-L21 (Pico4Button)",
    ],
)
async def test_generic_type_alone_or_with_another_model_is_not_detected(
    hass, register_pico, model
):
    device = register_pico(model=model)
    raw = {"device_id": device.id, "buttons": {GROUP_BUTTONS[0]: scene_action("test")}}

    with pytest.raises(ValueError, match="Specify 'type' explicitly"):
        parse_pico_config(hass, {}, raw)


async def test_two_group_configuration_rejects_an_assigned_entity_group(hass):
    with pytest.raises(ValueError, match="lights"):
        parse_pico_config(
            hass,
            {},
            {
                "device_id": "pico",
                "type": "4B2G",
                "buttons": {GROUP_BUTTONS[0]: scene_action("test")},
                "lights": "light.test",
            },
        )


@pytest.mark.parametrize(
    "model,hardware,wire_buttons,explicit",
    [
        ("Pico4Button2Group", "Pico4Button2Group", GROUP_BUTTONS, False),
        ("PJ2-4B-GWH-L21 (Pico4Button)", "Pico4Button", FLAT_BUTTONS, False),
        ("Pico4Button", "Pico4Button", FLAT_BUTTONS, True),
    ],
)
async def test_each_reported_position_runs_only_its_own_action(
    registry_pico, register_pico, model, hardware, wire_buttons, explicit
):
    device = register_pico(model=model)
    raw = {
        "device_id": device.id,
        "buttons": {button: scene_action(button) for button in GROUP_BUTTONS},
    }
    if explicit:
        raw["type"] = "4B2G"
    assert await registry_pico.setup([raw])

    expected = []
    for wire_button, group_button in zip(wire_buttons, GROUP_BUTTONS, strict=True):
        registry_pico.tap(wire_button, device=device.id, type=hardware)
        await registry_pico.drain()
        expected.append(("scene", "turn_on", {"entity_id": f"scene.{group_button}"}))
        assert registry_pico.calls == expected


async def test_two_group_hold_and_double_tap_remain_independent(registry_pico):
    first_group, second_group = GROUP_BUTTONS[1:3]
    assert await registry_pico.setup(
        [
            {
                "device_id": "pico",
                "type": "4B2G",
                f"{first_group}_tap": scene_action("first_tap"),
                f"{first_group}_hold": scene_action("first_hold"),
                f"{second_group}_tap": scene_action("second_tap"),
                f"{second_group}_double_tap": scene_action("second_double"),
            }
        ]
    )

    registry_pico.fire("button_2", type="Pico4Button")
    first = await registry_pico.next_call()
    assert first == ("scene", "turn_on", {"entity_id": "scene.first_hold"})
    registry_pico.fire("button_2", "release", type="Pico4Button")
    await registry_pico.drain()
    registry_pico.tap("button_3", type="Pico4Button")
    registry_pico.tap("button_3", type="Pico4Button")
    await registry_pico.drain()

    assert registry_pico.calls == [
        first,
        ("scene", "turn_on", {"entity_id": "scene.second_double"}),
    ]


async def test_generic_events_are_scoped_and_scene_remotes_still_work(registry_pico):
    assert await registry_pico.setup(
        [
            {
                "device_id": "groups",
                "type": "4B2G",
                "buttons": {GROUP_BUTTONS[0]: scene_action("group")},
            },
            {
                "device_id": "scene",
                "type": "4B",
                "buttons": {"button_1": scene_action("classic")},
            },
        ]
    )

    registry_pico.tap("button_1", device="groups", type="Pico4ButtonScene")
    registry_pico.tap(GROUP_BUTTONS[0], device="groups", type="UnknownPico")
    registry_pico.tap("button_1", device="scene", type="Pico4Button")
    registry_pico.tap("button_1", device="unknown", type="Pico4Button")
    await registry_pico.drain()
    assert registry_pico.calls == []

    registry_pico.tap("button_1", device="scene", type="Pico4ButtonScene")
    await registry_pico.drain()
    assert registry_pico.calls == [("scene", "turn_on", {"entity_id": "scene.classic"})]

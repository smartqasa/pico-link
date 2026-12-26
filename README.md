# Pico Link

Use a Lutron Pico remote to control Home Assistant lights, shades, fans,
speakers, and switches. Start with the built-in button actions, then change
one gesture at a time. For example, a tap on **On** can turn on the kitchen
lights and a double tap can set the whole room for dinner.

[Install](#install-pico-link) · [Set up a remote](#set-up-your-first-remote) · [Button examples](#make-a-button-your-own) · [Configuration guide](docs/guide.md)

## Install Pico Link

**Before you start**, pair your remote with a Lutron bridge and check that
it appears under **Settings → Devices & services → Lutron Caséta**. Pico Link
uses the press and release events from [Lutron Caséta](https://www.home-assistant.io/integrations/lutron_caseta/).
The separate **Lutron** integration uses a different event format.

1. [Open Pico Link in Home Assistant Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=smartqasa&repository=pico-link&category=integration).
   If you need to add it manually, open **Custom repositories**, enter
   `https://github.com/smartqasa/pico-link`, and choose **Integration**.
2. Select **Pico Link → Install**. If you use HACS instead, add the same
   repository under **Custom repositories** and choose **Download**.
3. Restart Home Assistant and refresh your browser.

[Manual installation and requirements](docs/guide.md#manual-installation)

## Choose your configuration method

Use one method for all your Picos.

- **Visual editor** — As an administrator, go to **Settings → Devices & services → Add integration → Pico Link**.
  Choose **UI** and finish setup. Open **Pico Link** in the sidebar or
  select **Configure** on the integration.
- **YAML** — Follow the [YAML setup](docs/guide.md#yaml-setup) and restart
  Home Assistant. You can skip the visual editor.

Already have a configuration file? [Import your remotes](docs/guide.md#importing-yaml-and-switching-methods)
if you want to edit them visually. An explicit `config_method: yaml` keeps
the visual editor read-only.

## Set up your first remote

This example uses a five-button Pico and a kitchen light.

1. Select **Add Pico**, then choose the physical remote. Pico Link detects
   its button layout.
2. In **Remote & targets**, select your kitchen light or light group.
3. Select **Save changes**. Pick up the remote and try **On**, **Raise**,
   **Lower**, and **Off**. Hold **Raise** to brighten or **Lower** to dim.

![Pico Link with Kitchen Pico selected. The remote preview is on the left and the Tap, Hold, and Double tap settings are on the right.](docs/images/ui-workspace.png)

The on-screen remote selects a button for editing. Use the physical remote to
test it. Saving applies all changes and stops any running Pico Link actions.
There’s no need to restart Home Assistant after an editor save.

| If you have… | Start here |
| --- | --- |
| A paddle or two-button Pico | Assign a light. Tap to switch it on or off, or hold to brighten or dim. |
| A four-button scene Pico | Choose [actions and targets for each button](docs/guide.md#four-button-scene-picos). |
| A two-group Pico | Assign [one light or light group per pair](docs/guide.md#four-button-two-group-picos). Each pair can have its own On brightness. |
| A Pico for shades, fans, or speakers | Check the [button map for your device](docs/guide.md#default-button-behavior). |

## Make a button your own

**Double tap On for dinner lighting**

1. Create or choose a scene in Home Assistant, such as *Dinner*.
2. Open your Pico, select **Button actions**, and select **On** in the preview.
3. Choose **Double tap → Custom actions → Add action**. Search for
   `scene.turn_on` and choose your scene as the target.
4. Select **Save changes**, then double tap **On** on the remote.

A single tap still turns on the kitchen light. It now waits briefly for
a possible second tap. Adjust the [double-tap window](docs/guide.md#double-tap-timing)
under **Timing** if needed.

**Try another shortcut**

- [Cycle light colors](docs/guide.md#cycle-light-colors) with the middle button.
- [Share a Stop action](docs/guide.md#use-shared-defaults) across several rooms.
- [Change color temperature on tap](docs/guide.md#example-color-temperature-taps-with-normal-dimming-holds)
  while keeping dimming on hold.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| A press does nothing | In **Developer tools → Events**, listen for `lutron_caseta_button_event`. Press and release the button. If both events arrive, check the selected remote, targets, and gesture in Pico Link. |
| The picture has the wrong buttons | Open **Remote & targets → Advanced → Pico layout** and select the [matching layout](docs/guide.md#pico-type-automatic-or-explicit). |
| The editor is read-only | Check your administrator access and [which configuration method is active](docs/guide.md#choose-your-configuration-method). |

[Full troubleshooting guide](docs/guide.md#troubleshooting-and-updates) · [Settings reference](docs/guide.md#settings-reference) · [Report an issue](https://github.com/smartqasa/pico-link/issues) · [Support Pico Link](https://buymeacoffee.com/smartqasa)

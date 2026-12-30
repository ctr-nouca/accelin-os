# Display accessibility in Accelin

**Recording note** — We recorded these three keyboard demonstrations in a virtual machine running an Accelin development build. All three videos are silent by design. In [other Accelin demonstrations with audio](../README.md), the virtual machine recording may make screen reader speech sound muffled or distorted at times.

The walkthroughs below describe the visible changes. Each screenshot opens at full size when selected.

With the Crystal Midnight theme, select **Reduce transparency** in the taskbar settings before using Magnifier. This lets Magnifier control the display.

## Change magnification with the keyboard

[Watch Magnifier change from 150% to 200% and back to normal (19 seconds, silent MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/display-accessibility/magnifier.mp4)

1. The desktop opens at normal size. Zoom is set to 150%, but **Enable magnifier** is unchecked.
2. At about 3 seconds, press **Space** to enable magnification. The controls grow and the status line confirms 150%.
3. At about 7 seconds, press **Tab** to focus **Zoom**, then **Down Arrow** to select 200%. The settings window now fills most of the screen.
4. Press **Shift+Tab** to return to the checkbox. Press **Space** to restore the normal view. The 200% setting remains selected for next time.

![Normal view with desktop icons, the taskbar and a small Magnifier window. The status reads Magnifier off.](magnifier-start.png)

![At 150% the enabled checkbox has keyboard focus. The enlarged window still has wallpaper visible around it.](magnifier-150.png)

![At 200% the Zoom list has a bright focus outline. The enlarged settings window occupies nearly the whole view.](magnifier-200.png)

## Preview and keep high contrast

[Watch the high contrast confirmation dialog (16 seconds, silent MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/display-accessibility/high-contrast.mp4)

In **Accessibility**, open **Quick Access** and focus **High contrast**. At about 3 seconds, **Space** starts a preview. Black panels replace the dark grey background, and white outlines separate the controls. The confirmation dialog offers a way to restore the previous appearance. In the recording, **Tab** moves to **Keep Appearance** and **Enter** saves the change.

![Before the preview, Quick Access uses dark grey panels. The High contrast checkbox is empty.](standard.png)

![After confirmation, High contrast is checked. White borders outline the controls on black panels and the status confirms the appearance was saved.](high-contrast.png)

## Follow the text cursor while reading

[Watch the magnified view follow the cursor in Accelin Text Editor (24 seconds, silent MP4)](https://raw.githubusercontent.com/ctr-nouca/accelin-os/main/docs/demos/display-accessibility/reading.mp4)

A fictional library schedule opens in Text Editor. At about 3 and 8 seconds, **Super+Shift+Up Arrow** enlarges the text in two steps. The right ends of long lines move beyond the visible area. From about 13 seconds, **Down Arrow** moves the cursor through the schedule and the magnified view follows it. At about 21 seconds, **Super+Escape** restores the full desktop.

![Full desktop with a Text Editor window showing the entire sample schedule titled A day at the library.](library.png)

![Enlarged schedule with a welcome at 10:00, reading circle at 11:00, lunch at 12:30 and creative writing workshop at 14:00.](reading.png)

[Browse all Accelin demonstrations](../README.md)

# Changelog

## Unreleased

## 0.1.0 - 2026-12-17

- Packaging: the application id is now `com.michilinux.MichiCalc`, after the michilinux.com domain. The desktop entry, the metainfo file and the icons take the new name.
- **Errors:** messages and the danger colour use the red of the Michi Linux palette (`#F87171` dark, `#B91C1C` light) instead of pink.
- **Themes:** Michi Carbonfox takes every colour from the Michi Linux palette: keys are a step lighter, and
  warnings use `#E5C07B` instead of the accent orange. Michi Carbonfox Light is built in. A user theme falls back to
  the built-in theme of its `mode`. The unused tokens (`tooltip`, `selection`, `row_selected`, `strip*`,
  `control*`, `orange`, `blue`, `teal`, `purple`, `pink`, `indigo`) are gone, and `warning` is new.
- **Orange text:** operators, the memory and parenthesis indicators, the statistics label and the mode icon use
  the new `accent_text` token: `#FF9F43` on the dark theme and `#A85400` on the light one, as in michi-editor.
- **Fonts:** the interface uses Ubuntu and the display Fira Code, falling back to `sans-serif` and `monospace`.
- **Icon:** a new icon, in the style of the other Michi Linux apps.
- **Keypad icons:** the symbol keys (`+ − × ÷ = ± √ % π .` and the parentheses) are drawn as icons, like backspace and
  1/x, so they share one stroke. The warning bar closes with an icon instead of a `×`.
- **Metadata:** the AppStream name is Calculator, as in the desktop entry, and a 0.1.0 release that was never
  published is no longer listed.

## 0.1.0-rc2 - 2026-12-07

- **Packaging:** the `.deb` and `.rpm` file names no longer contain a `~`, which GitHub rewrites, so their entries in
  `SHA256SUMS` match the published files. Everything else is as in 0.1.0-rc1.

## 0.1.0-rc1 - 2026-12-07

- **Standard and Scientific modes**: memory, percent, square root and
  reciprocal; precedence and parentheses; trigonometry in degrees, radians and grads with Inv and Hyp; logarithms,
  powers, factorial, `π`, `Exp`, `F-E`, `dms` and `Int`; Hex, Dec, Oct and Bin with logic operators on 64-bit
  integers; and statistics.
- **Interface:** a modern layout with a visible mode selector, drawn from theme tokens. Each mode has its own
  window size and minimum; the compositor has the last word, and a tiling one sizes the window itself.
- **Themes:** Michi Carbonfox is built in; other themes are TOML files in `~/.config/michi-calc/themes/`, as TOML
  files with a name, a base `mode` and a `[colors]` table.
- **Settings:** `~/.config/michi-calc/config.toml` sets the theme, the starting mode, digit grouping and the angle
  unit. A bad file gives the defaults and a warning in the window.
- **Keyboard and clipboard:** every key works from the keyboard, and `Ctrl+C` / `Ctrl+V` copy and paste the display.
- **Toolkit:** Iced with its software renderer, which takes about a fifth of the memory of the first version
  (24 MB resident against 100 MB) because it loads no GPU drivers. The window draws its own close button and drag
  area.
- **Packaging:** the application id is `io.github.michilinux.MichiCalc`. A release publishes a tarball, a `.deb`, an
  `.rpm` and an AppImage, with their checksums. `just install` installs under `~/.local`, and
  `just release` tags a version.

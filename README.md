# Aether Prism Glass — Windows 11 Custom Cursor Pack

A liquid-glass custom cursor pack for Windows 11 featuring iridescent glow halos, bevel reflections, and smooth animations—paired with an optional Python desktop overlay for real-time glow trails and click ripples.

## What's Included

- **15 animated cursors (`.ani`)** with smooth motion effects (including Busy spinner and Link select)
- **5 static backup cursors (`.cur`)**
- **`Install.inf`** for quick Windows 11 cursor scheme registration
- **`Desktop_GlowTrail_Overlay.py`** — optional Python script that adds a real-time glowing cursor trail and click ripples on your desktop
- **Visual preview sheet** and **interactive HTML/JavaScript web preview**

## How to Install (Windows 11)

1. Download **`AetherPrism-Glass-Cursors-Win11.zip`** from the **Releases** section on the right (or click **Code → Download ZIP**).
2. Right-click the ZIP file and select **Extract All…** into a permanent folder (keep this folder in place so Windows doesn't reset your cursors).
3. Open the extracted folder, right-click **`Install.inf`**, and select **Install**.
   - *On Windows 11, click **Show more options** first if **Install** doesn't appear directly.*
4. Press `Win + R`, type `main.cpl`, and press **Enter** to open **Mouse Properties**.
5. Open the **Pointers** tab, select **Aether Prism Glass** under **Scheme**, and click **Apply** → **OK**.

## Optional: Glowing Trail & Click Ripple Overlay

To enable real-time glowing cursor trails and click ripples on Windows 11:

1. Make sure Python 3 is installed on your PC.
2. Open PowerShell or Command Prompt inside the extracted folder.
3. Run:
   ```powershell
   python Desktop_GlowTrail_Overlay.py
   ```
4. Close the terminal window (or press `Ctrl + C`) whenever you want to stop the overlay.

## How to Uninstall / Revert

1. Press `Win + R`, type `main.cpl`, and press **Enter**.
2. On the **Pointers** tab, switch **Scheme** back to **Windows Default**, then click **Apply** → **OK**.
3. Delete the extracted folder from your PC.

## License

This project is open source under the [MIT License](LICENSE) — © 2026 Prashant Pal (`sharkbitts`).

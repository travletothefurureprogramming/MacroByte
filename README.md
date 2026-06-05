# 🚀 MacroByte - My Custom 3-Key Macropad

Welcome to my custom DIY Hackpad project! This is a compact, 3-key mechanical macropad designed from scratch using **KiCad** for the PCB, **Fusion 360** for the case, and programmed in Python using the **KMK Firmware** over CircuitPython.

It is specifically tailored to speed up my programming workflow with automated shortcuts.

---

## 🛠️ Features & Shortcuts
* **Key 1:** Quick Copy (`Ctrl + C`)
* **Key 2:** Automated Git Push (`git push` + Auto-Enter)
* **Key 3:** Toggle Code Comment (`Ctrl + /`)

---

## 📸 Design & Gallery

### 3D Render / Completed Macropad
<img width="851" height="647" alt="Screenshot 2026-06-05 183815" src="https://github.com/user-attachments/assets/beeb2300-fa5f-4653-92a9-17e2818c783d" />
<img width="1043" height="802" alt="Screenshot 2026-06-05 183806" src="https://github.com/user-attachments/assets/ea9006c2-e8b1-40a4-9e83-e0597cea75ce" />


### Schematic Diagram
<img width="391" height="323" alt="Screenshot 2026-06-05 183433" src="https://github.com/user-attachments/assets/a205e291-e45c-4488-a526-26f1917e730c" />


### PCB Layout
<img width="257" height="296" alt="Screenshot 2026-06-05 183502" src="https://github.com/user-attachments/assets/3c0dc0c0-65ae-4890-acfe-07c1a77f64f4" />


### Case Design (3D View)
<img width="1092" height="741" alt="Screenshot 2026-06-05 182650" src="https://github.com/user-attachments/assets/ac5a7993-32a0-461c-8160-f797dca71be3" />


---

## 📊 Bill of Materials (BOM)

| Component | Quantity | Description | Source / Link |
| :--- | :---: | :--- | :--- |
| **Seeeduino Xiao RP2040** | 1 | Microcontroller (Main Brain) | Seeed Studio |
| **Mechanical Switches** | 3 | Cherry MX style switches (e.g., Gateron/Outemu) | Local / Online |
| **Keycaps** | 3 | Any MX-compatible keycaps | Custom / Spare |
| **Custom PCB** | 1 | Custom manufactured PCB from KiCad files | JLCPCB / PCBWay |
| **3D Printed Case** | 1 | Top plate & bottom case (PLA/PETG) | Self-printed |
| **M3 Screws & Standoffs**| 4 | For sandwich-mount assembly | Hardware Store |

---

## 💻 Firmware Setup

This macropad runs on **KMK Firmware** via **CircuitPython**.

### How to install:
1. Flash **CircuitPython 9.x** onto the Seeeduino Xiao RP2040.
2. Copy the `kmk` folder into the `CIRCUITPY` drive.
3. Save the `main.py` code (provided in this repo) to the root directory.

---

## 👥 Credits
Project created as part of the Hack Club Hackpad initiative.

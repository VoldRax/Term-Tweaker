# 🚀 TermTweaker

**TermTweaker** is a terminal customization utility written in Python that makes it easy to personalize your Bash environment without manually editing your `.bashrc`.

Instead of directly modifying `.bashrc`, TermTweaker stores all of its changes in a separate configuration file (`~/.termtweaker.sh`) and automatically sources it from your `.bashrc`. This keeps your shell configuration clean, modular, and easy to maintain.

---

## ✨ Features

### 🎨 Custom RGB Prompt

* Set your Bash prompt to **any RGB color**.
* Uses **True Color (24-bit ANSI)** escape sequences.
* Live color preview before restarting the terminal.
* Automatically replaces previous prompt settings.

Example:

```text
[user@hostname ~]$
```

with any color you choose.

---

### ⚡ Alias Manager

Manage Bash aliases without touching `.bashrc`.

Features include:

* View all managed aliases
* Add new aliases
* Delete existing aliases

Example:

```bash
alias ll='ls -la'
alias gs='git status'
alias update='sudo pacman -Syu'
```

---

### 🛡 Automatic Backups

Every time TermTweaker starts it creates backups of:

* `.bashrc`
* `.termtweaker.sh`

Backups are stored inside:

```text
~/.termtweaker_backups/
```

with timestamps such as:

```text
bashrc_20260713_204500.bak
termtweaker_20260713_204500.bak
```

---

### 📂 Clean Configuration

Instead of filling your `.bashrc` with generated code, TermTweaker adds only one block:

```bash
if [ -f ~/.termtweaker.sh ]; then
    source ~/.termtweaker.sh
fi
```

Everything else is stored inside:

```text
~/.termtweaker.sh
```

---

## 📁 Project Structure

```text
TermTweaker/
│
├── termtweaker.py
├── README.md
│
└── Generated Files
    ├── ~/.termtweaker.sh
    └── ~/.termtweaker_backups/
```

---

## ⚙ Requirements

* Python 3.8+
* Linux
* Bash

No external Python libraries are required.

Only Python's standard library is used:

* os
* shutil
* datetime
* pathlib

---

## ▶ Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project:

```bash
cd TermTweaker
```

Run:

```bash
python termtweaker.py
```

---

## 📖 Usage

When launched you'll see:

```text
====================================
        TERMTWEAKER
====================================

1. Set Custom RGB Prompt
2. View Aliases
3. Add Alias
4. Delete Alias
5. Exit
```

Choose an option and follow the prompts.

---

## 🎨 Choosing Prompt Colors

TermTweaker accepts RGB values.

Example:

```text
255,0,0
```

Bright Red

```text
0,255,0
```

Green

```text
30,144,255
```

Dodger Blue

```text
255,105,180
```

Hot Pink

```text
138,43,226
```

Blue Violet

---

## 🔄 Applying Changes

After making changes run:

```bash
source ~/.bashrc
```

or simply open a new terminal.

---

## 🔒 Safety

TermTweaker is designed to be safe.

* Never overwrites `.bashrc`
* Creates automatic backups
* Stores customizations separately
* Easy to remove

To uninstall:

1. Delete

```text
~/.termtweaker.sh
```

2. Remove the source block from

```text
~/.bashrc
```

3. (Optional) Delete

```text
~/.termtweaker_backups/
```

---

## 🛠 Current Features

* ✅ RGB Prompt Generator
* ✅ Alias Manager
* ✅ Automatic Backups
* ✅ Modular Bash Configuration

---

## 🚧 Planned Features

* Prompt Themes
* Prompt Builder
* Git Branch Prompt
* Battery Percentage Display
* System Information Prompt
* Random Prompt Colors
* Welcome Banner Generator
* ASCII Art Generator
* Environment Variable Manager
* PATH Manager
* History Manager
* Function Manager
* Package Manager Shortcuts
* Terminal Theme Presets
* Startup Commands
* Shell Variables Manager
* Backup Restore Menu
* Import/Export Configurations
* Plugin System
* Custom Bash Functions
* Prompt Icons
* Prompt Segments
* Powerline-style Prompt
* Interactive Configuration Wizard

---

## 🤝 Contributing

Contributions are welcome.

Ideas, bug reports, feature requests, and pull requests are appreciated.

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author 

Developed with ❤️ using Python for Linux terminal customization.

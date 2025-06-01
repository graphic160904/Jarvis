You're encountering an error while installing `pyaudio` because it depends on the **PortAudio** library, which is **not installed on your system**. The key part of the error is:

```
fatal error: 'portaudio.h' file not found
```

This means the `portaudio` C header files (needed to compile the PyAudio native module) are missing.

### ✅ Solution for macOS (Apple Silicon or Intel):

To resolve this, you need to:

---

### 1. **Install PortAudio via Homebrew**

If you don’t already have [Homebrew](https://brew.sh), install it first by running in terminal:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then install `portaudio`:

```bash
brew install portaudio
```

---

### 2. **Try Installing PyAudio Again**

Now that `portaudio` is installed, try installing `pyaudio` again:

```bash
pip install pyaudio
```

---

### ⚠️ If you're using a **Python virtual environment** (`.venv`), make sure you're in it before running the pip command:

```bash
source .venv/bin/activate
```

Then run:

```bash
pip install pyaudio speechrecognition
```

---

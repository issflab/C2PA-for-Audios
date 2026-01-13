# C2PA For Audios

## Repo Structure

```
.
├── write.py            # Embeds (signs) C2PA metadata into audio
├── verify.py           # Extracts and displays embedded C2PA metadata
├── manifest.json       # C2PA manifest (claims & assertions)
├── c2patool.exe        # C2PA signing & verification binary
├── ffmpeg.exe          # Audio conversion tool (AAC/M4A)
├── README.md
```

> `c2patool.exe` and `ffmpeg.exe` must be present in the same directory
> or available in your system PATH.

---

### Required executables

* `c2patool.exe`
* `ffmpeg.exe`

These executables are invoked directly by the Python scripts using `subprocess`.

* **`ffmpeg.exe`**

  * Converts audio into a C2PA-compatible container (`.m4a`)
  * Ensures AAC encoding for metadata embedding

* **`c2patool.exe`**

  * Cryptographically signs the audio file
  * Embeds the C2PA manifest inside the container
  * Extracts and verifies provenance metadata

---

## Important Notes

* Converting a signed file again will **remove the C2PA metadata**.
---
Here’s a README-ready section that explains **how to use it (commands)**, **how it works**, and **what to change in `manifest.json`** (in simple words).

---

## How to use (commands)

### 1) Sign / Embed C2PA into audio

```bash
python write.py path/to/audio.wav
```

You can also pass:

```bash
python write.py path/to/audio.mp3
python write.py path/to/audio.m4a
python write.py path/to/audio.mp4
```

**Output**

* If input is `.wav/.mp3` → it will create `audio.m4a` first
* Then it creates the signed file:

  * `audio_signed.m4a`

**This `*_signed.m4a` is the file that contains the embedded C2PA manifest.**

---

### 2) Verify / Read embedded C2PA metadata

```bash
python verify.py path/to/audio_signed.m4a
```

This prints the embedded **assertions** and details from the C2PA manifest.

---

## How it works (simple steps)

### `write.py` (signing)

1. **Takes your audio**
2. If needed, **converts to `.m4a`** using `ffmpeg.exe`
   (C2PA works best in container formats like M4A/MP4)
3. Runs `c2patool.exe` with your `manifest.json`
4. `c2patool` **embeds** the manifest + **cryptographic signature** into the `.m4a` container
5. Produces `*_signed.m4a`

### `verify.py` (checking)

1. Runs `c2patool.exe <file> --detailed`
2. Parses the JSON output
3. Prints what claims/assertions exist inside the signed file

---

## What are we embedding?

You are embedding **C2PA provenance metadata**, not modifying audio.

Embedded:

* Manifest (JSON content)
* Assertions (creator/tool/actions/timestamps)
* Cryptographic signature (to detect tampering)

Not embedded:

* Audio watermark inside the waveform
* Any inaudible signal

So: **audio sound stays the same**, only metadata is added in the file container.

---

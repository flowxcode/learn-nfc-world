# Project Brief — learn-nfc-world

## Audience
Security engineers with expertise in:
- **NFC / RFID** — contactless communication, reader/card protocols
- **Smart Cards** — ISO 14443-A, ISO 7816-4, T=CL transport
- **Secure Elements** — embedded SE, eSIM, TEE, mobile NFC (HCE)
- **Chips & Hardware** — NXP (MIFARE, NTAG, PN532…), Infineon SLx, Samsung S3Fx, Thales
- **Cryptography** — AES, 3DES, RSA, ECC, key management, SAM modules
- **Access Control** — physical access, logical access, multi-application cards
- **Automotive** — smart car entry, UWB/NFC car keys, CCC Digital Key spec

## Daily Output
One small **.html** learning page per day, 1–2 screen-heights long.

### Page structure (adapt as needed)
1. **Title + short intro** — what the topic is and why it matters
2. **Key concepts** — clear, engineer-level explanations; no hand-waving
3. **Diagrams / visuals** — ASCII art, SVG inline, or `<canvas>` where useful
4. **Code snippets** — real bytes, APDUs, Python/C pseudo-code, hex dumps
5. **Practical example** *(optional)* — a mini exercise, wireshark trace, command sequence, or card interaction if it adds value

### Style rules
- Self-contained single `.html` file (no external dependencies unless CDN is fine)
- Clean, minimal CSS — readable on screen and when printed
- Dark-code-block friendly; use `<pre><code>` with a subtle background
- Keep it dense but scannable: use `<h2>`, `<h3>`, `<details>` for collapsible sections when content is long
- Filename convention: `YYYY-MM-DD_topic-slug.html`

## Publishing workflow
- Each page is committed and pushed to the **public GitHub repo** (`learn-nfc-world`)
- Anyone can open the `.html` directly from the repo (clone or GitHub raw/Pages)
- Keep pages self-contained — no local assets, no build step required

## What to tell me each day
Just provide the **topic** (e.g. "ISO 7816-4 SELECT command", "MIFARE Classic authentication flow", "NFC Forum Type 4 tag NDEF").  
I will generate the full HTML page ready to commit and push.

# TI-ULA OAuth Integration

This package includes:

- manifest.oauth.json
- TI-ULA_OAuth.ps1 (PowerShell script)
- tiula_auth.py (Python script)

## Usage

1. Scripts already contain your Client ID: Ov23li0VT0cftraYJEaO
2. Run the script:
   - PowerShell: `./TI-ULA_OAuth.ps1`
   - Python: `python tiula_auth.py`
3. It will open the OAuth authorization flow in your browser using GitHub.

All redirect URLs point to `https://ti-ula.github.io/oauth/callback`, which is stateless and payment-free.

## Authored by A©tor
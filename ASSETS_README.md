Asset generation

I added a helper script to generate PNG and favicon assets from the `logo_astra.svg` source.

Steps to generate assets locally:

1. Activate your virtualenv (PowerShell):

```powershell
& env\Scripts\Activate.ps1
```

2. Install required packages:

```powershell
pip install cairosvg pillow
```

3. Run the generator:

```powershell
python scripts\generate_assets.py --svg static/img/logo_astra.svg --out static/img/
```

Files produced:
- `static/img/logo_astra-256.png`
- `static/img/logo_astra-128.png`
- `static/img/logo_astra-64.png`
- `static/img/favicon-32x32.png`
- `static/img/favicon.ico`

If you want, I can run the generator here, but it requires `cairosvg` and `Pillow` in the environment. Tell me if you want me to attempt running it now.
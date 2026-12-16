"""Report what this Python environment can do. Run first in any new setup."""
import sys, importlib, platform
print("Python", sys.version.split()[0], "on", platform.system())
for name in ["numpy", "pandas", "scipy", "statsmodels", "matplotlib", "plotly", "cvxopt", "yfinance"]:
    try:
        m = importlib.import_module(name)
        print(f"  {name:12s} OK  {getattr(m, '__version__', '')}")
    except Exception as e:
        print(f"  {name:12s} missing")
try:
    import urllib.request
    urllib.request.urlopen("https://fred.stlouisfed.org", timeout=5)
    print("  network      OK")
except Exception:
    print("  network      blocked")

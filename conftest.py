import sys, os
sys.path.insert(0, os.path.dirname(__file__))
for sub in ("kuwait", "bahrain", "monaco_eu"):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), sub))

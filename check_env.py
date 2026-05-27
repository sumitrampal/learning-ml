#!/usr/bin/env python3
"""Phase 0 environment verification — AMD ROCm stack."""

import sys
import importlib

PACKAGES = [
    "torch", "transformers", "datasets", "peft", "trl", "accelerate",
    "sentence_transformers", "diffusers", "langchain", "llama_index",
    "chromadb", "gradio", "fastapi", "bitsandbytes", "vllm",
]

OK, WARN = [], []

print(f"Python: {sys.version}\n")
print(f"{'Package':<25} {'Status':<10} {'Version'}")
print("-" * 55)

VERSION_OVERRIDES = {
    "llama_index": "llama_index.core",
}

for pkg in PACKAGES:
    try:
        ver_pkg = VERSION_OVERRIDES.get(pkg, pkg)
        mod = importlib.import_module(ver_pkg)
        ver = getattr(mod, "__version__", "?")
        print(f"{pkg:<25} {'OK':<10} {ver}")
        OK.append(pkg)
    except Exception as e:
        print(f"{pkg:<25} {'MISSING':<10} {str(e)[:30]}")
        WARN.append(pkg)

print("\n--- GPU ---")
try:
    import torch
    if torch.cuda.is_available():
        props = torch.cuda.get_device_properties(0)
        print(f"Device:  {props.name}")
        print(f"VRAM:    {props.total_memory / 1e9:.1f} GB")
        x = torch.ones(100, device="cuda")
        print(f"Compute: OK (tensor sum = {x.sum().item()})")
    else:
        print("WARNING: torch.cuda.is_available() = False")
except Exception as e:
    print(f"GPU check failed: {e}")

print(f"\n✓ {len(OK)} packages OK   ✗ {len(WARN)} missing: {WARN or 'none'}")

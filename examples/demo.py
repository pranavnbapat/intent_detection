from src.intent_detection.pipeline import run_prefilter

tests = [
    "UseofdronesinNorway",
    "Use of dornes in nowray",
    "Use of drones in Norway",
    "Good morning!",
    "fiughdsifdsfidngdl ng",
    "You are an idiot.",
]

for t in tests:
    v = run_prefilter(t)
    print(f"\n{t!r}")
    print(f"  lang={v.language} ({v.lang_conf:.2f})  pPPL={v.pppl:.1f}")
    print(f"  nonsense={v.nonsense_score:.2f}  toxicity={v.toxicity:.2f}  action={v.action}")
    print(f"  debug={v.debug}")

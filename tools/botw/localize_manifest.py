#!/usr/bin/env python3
"""Make the BOTW package manifest follow the game's language instead of always reading USen.

The message aliases in "msbt" point at romfs:/Pack/Bootup_USen.pack#Message/Msg_USen.product.ssarc#...
This rewrites them to Bootup_{REGION}{LANG}.pack / Msg_{REGION}{LANG}.product and adds "msbt_lang",
which maps the language the game is given to a [REGION, LANG] pair (the runtime substitutes them,
see docs/PACKAGE_FORMAT.md section 3.11). "msbt_lang_fallback" stays ["US","en"].

Text-level edit on purpose: the manifest stays byte-identical apart from these changes.
Idempotent. Standard library only.

    python3 tools/botw/localize_manifest.py [packages/BreathOfTheWild/dualscreen/manifest.json]
"""
import json
import sys

DEFAULT = "packages/BreathOfTheWild/dualscreen/manifest.json"

# BOTW message folders: USen USes USfr EUen EUes EUfr EUde EUit EUnl EUru JPja KRko CNzh TWzh.
# Portuguese is not a BOTW language, so it falls back to English like the game does.
MSBT_LANG = {
    "AmericanEnglish": ["US", "en"],
    "BritishEnglish": ["EU", "en"],
    "French": ["EU", "fr"],
    "CanadianFrench": ["US", "fr"],
    "LatinAmericanSpanish": ["US", "es"],
    "Spanish": ["EU", "es"],
    "German": ["EU", "de"],
    "Italian": ["EU", "it"],
    "Dutch": ["EU", "nl"],
    "Russian": ["EU", "ru"],
    "Japanese": ["JP", "ja"],
    "Korean": ["KR", "ko"],
    "SimplifiedChinese": ["CN", "zh"],
    "TraditionalChinese": ["TW", "zh"],
    "Portuguese": ["EU", "en"],
    "BrazilianPortuguese": ["US", "en"],
}


def main(path):
    raw = open(path, encoding="utf-8").read()
    out = raw.replace("Bootup_USen.pack", "Bootup_{REGION}{LANG}.pack")
    out = out.replace("Msg_USen.product", "Msg_{REGION}{LANG}.product")
    if '"msbt_lang":' not in out:
        anchor = '"msbt_lang_fallback"'
        if out.count(anchor) != 1:
            sys.exit("expected exactly one msbt_lang_fallback key")
        table = json.dumps(MSBT_LANG, separators=(",", ":"))
        out = out.replace(anchor, '"msbt_lang":' + table + "," + anchor)
    json.loads(out)  # must still parse
    if "USen" in out:
        print("warning: USen still present (", out.count("USen"), "times)", file=sys.stderr)
    if out != raw:
        open(path, "w", encoding="utf-8", newline="").write(out)
    print("ok:", path, "{REGION}{LANG} paths:", out.count("{REGION}{LANG}"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)

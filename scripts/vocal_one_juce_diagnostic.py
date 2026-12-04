#!/usr/bin/env python3
"""Emit fixed categories and numeric locations, never compiler text or paths."""
import re
import sys
from pathlib import Path

FILES = ("PluginProcessor.cpp", "PluginProcessor.h", "ProcessorTests.cpp",
         "NeutralEngine.h", "MixFoundation.h", "GainModule.h", "BypassMixer.h")
PATTERNS = (
    ("override_mismatch", r"marked .override., but does not override|does not override"),
    ("conflicting_return_type", r"conflicting return type"),
    ("exception_spec", r"exception specifier|looser exception specification"),
    ("missing_header", r"No such file or directory|file not found"),
    ("missing_member", r"has no member named|is not a member of"),
    ("unknown_identifier", r"was not declared|undeclared identifier|does not name a type"),
    ("no_matching_overload", r"no matching function|no viable|cannot convert|invalid conversion"),
    ("abstract_type", r"abstract type|pure virtual"),
    ("syntax", r"expected |stray |missing terminating"),
    ("link_undefined", r"undefined reference|unresolved external"),
    ("link_duplicate", r"multiple definition|duplicate symbol"),
    ("resource_exhaustion", r"Killed signal|out of memory|Cannot allocate memory"),
    ("warnings_as_errors", r"all warnings being treated as errors|\\[-Werror"),
)
SYMBOLS = ("getBypassParameter","getRawParameterValue","getParameterID","getParameter",
           "setBusesLayout","JucePlugin_Name","JuceHeader.h","juce_audio_utils",
           "ScopedJuceInitialiser_GUI","processBlockBypassed","createPluginFilter",
           "AudioParameterFloat","NormalisableRange","getLatencySamples",
           "convertTo0to1","setValueNotifyingHost","AudioProcessor","main")
def summarize(raw):
    seen = set()
    for line in raw.splitlines():
        if not re.search(r"(?:fatal )?error:|undefined reference|multiple definition|Killed signal|collect2:", line, re.I):
            continue
        category = next((key for key, pattern in PATTERNS if re.search(pattern, line, re.I)), "other_error")
        loc = "external_or_unknown"
        for name in FILES:
            match = re.search(r"(?:^|[/\\\\])" + re.escape(name) + r":([0-9]{1,6})(?::[0-9]{1,6})?:", line)
            if match:
                loc = name + ":" + str(int(match.group(1)))
                break
        # No arbitrary identifiers, code fragments, or diagnostic strings.
        symbols = ",".join(s for s in SYMBOLS if re.search(r"(?<![A-Za-z0-9_])"+re.escape(s)+r"(?![A-Za-z0-9_])",line)) or "none"
        seen.add((category,loc,symbols))
    return sorted(seen)[:30]

if __name__ == "__main__":
    for category, loc, symbols in summarize(Path(sys.argv[1]).read_text(errors="replace")):
        print(f"JUCE_DIAG category={category} location={loc} known_symbols={symbols}")

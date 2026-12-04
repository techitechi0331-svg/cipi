import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("diag", Path(__file__).with_name("vocal_one_juce_diagnostic.py"))
diag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diag)
raw = ("/secret/private/PluginProcessor.h:14:9: error: marked override, but does not override getBypassParameter PRIVATE_SENTINEL\n"
       "/secret/unknown.cpp:999: error: PRIVATE_SENTINEL\n"
       "source text PRIVATE_SENTINEL\n"
       "/secret/private/PluginProcessor.h:14:9: error: marked override, but does not override getBypassParameter PRIVATE_SENTINEL")
expected = [("other_error", "external_or_unknown", "none"),
            ("override_mismatch", "PluginProcessor.h:14", "getBypassParameter")]
assert diag.summarize(raw) == expected, "diagnostic classification or redaction failed"
assert diag.summarize("no errors here") == []
print("Diagnostic preflight: PASS")

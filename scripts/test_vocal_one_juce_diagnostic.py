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
for _, pattern in diag.PATTERNS:
    diag.re.compile(pattern)
assert diag.summarize("cc1: error: all warnings being treated as errors [-Werror]") == [("warnings_as_errors", "external_or_unknown", "none")]
assert diag.summarize(r"C:\private\ProcessorTests.cpp:9: error: PRIVATE_SENTINEL") == [("other_error", "ProcessorTests.cpp:9", "none")]
assert "PRIVATE_SENTINEL" not in repr(diag.summarize(raw))
for header in diag.PUBLIC_HEADERS:
    row = diag.summarize("/secret/vendor.cpp:12: fatal error: " + header + ": No such file or directory")
    assert len(row) == 1 and header in row[0][2].split(","), header
assert diag.summarize("/secret/vendor.cpp:12: fatal error: PRIVATE_SENTINEL.h: No such file or directory") == [("missing_header", "external_or_unknown", "none")]
assert diag.summarize("/secret/vendor.cpp:12: fatal error: 'gtk/gtk.h' file not found") == [("missing_header", "external_or_unknown", "gtk/gtk.h")]
assert diag.summarize("/secret/vendor.cpp:12: fatal error: PRIVATE_SENTINEL/gtk/gtk.h: No such file or directory") == [("missing_header", "external_or_unknown", "none")]
print("Diagnostic preflight: PASS")

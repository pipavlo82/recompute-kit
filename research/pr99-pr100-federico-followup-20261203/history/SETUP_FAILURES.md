# Setup failures retained

1. Copying the supplemental script as aux.py on Windows failed because AUX is a reserved device name. It was renamed boundary_probe.py before execution. No test verdict came from that failure.
2. The acquisition helper first used Path.read_text() with Windows cp1251 to read the UTF-8 script containing emoji. UnicodeDecodeError occurred before rewriting the script; the subsequent new CLI option was consequently absent. Explicit encoding="utf-8" corrected this setup helper. The initial digest harness is preserved in digest_initial.py. These failures are not protocol findings or mutation kills.

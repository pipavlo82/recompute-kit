# Reproduction (Linux)

Python3.12.3, Git, Docker28.5.1 were used. Source tar snapshots are immutable and include upstream CC0 notices. No credentials are required for the independent campaign.

```sh
python3 verify_evidence.py
python3 -B campaign.py /tmp/pr99-new-controls
```

Use a nonexistent output directory. campaign.py extracts the three supplied snapshots, runs153 observations (normal/repeat/-O),16 concurrent positives, actual cross-mutation token reuse and6 physical tool mutants. It preserves readable structured results even for documented false-positive cases. Compare SUMMARY.json to controls/SUMMARY.json; random nonce bytes and absolute paths intentionally differ. initial_campaign.py preserves a superseded historical expectation and is not the final acceptance script.

Native campaign on the exact snapshot:

```sh
mkdir /tmp/pr99-native-fresh
tar xf sources/pr99.tar -C /tmp/pr99-native-fresh
python3 /tmp/pr99-native-fresh/conformance/mutation-survival-v0/check.py
bash /tmp/pr99-native-fresh/conformance/mutation-survival-v0/self-check /tmp/pr99-native-self.json
python3 /tmp/pr99-native-fresh/tools/test_mutation_survival_self_check.py
python3 /tmp/pr99-native-fresh/tools/test_mutation_survival_cache_precondition.py
python3 /tmp/pr99-native-fresh/tools/test_mutation_inventory_nonempty.py
```

extra.py is the preserved acquisition-time orchestrator with explicit local paths. The portable commands above reproduce its native tests. For its MCP comparison, extract sources/main.tar separately and run the packaged extra-results/mcp_probe.py using an environment with mcp1.30.0, mounting each source read-only at /review and the probe at /probe.py, e.g. Docker --network none --entrypoint python. The recorded image is sha256:0a9f3dc82a91b5c7aa80ac53bda0908e01eb18bf5b4da4d931e773a8b82dd2b0; it is a local prerequisite, not bundled or promised downloadable. The probe replaces the executor and DNS; it must not execute arbitrary repositories. Expected: PR99 failed10, main failed0, both process exit0. A clean process exit is not a passed restriction control.

Manifests cover package payloads, excluding themselves and the containing ZIP/sidecar. Validate raw ZIP digest using its external .sha256 before extraction. All initial failed hypotheses are preserved; do not delete them to manufacture a green historical run.

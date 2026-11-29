# Non-streaming chat parser dispatch: validation evidence

PR source commit: 78bfe701019b6794d3774cb22847aa53ec0318cb
Validated base: 6d779a4ff1f8d1e5dd4c7990bb8c314f40b9cba5

The six source files in the manifest are identical to the tested Windows and
Linux copies. The human submitter reviewed every changed line and ran the
endpoint and cancellation suite: 18 passed in 148.18s (0:02:28).
The exact pytest command is at the start of human-tests-20261129T190518Z.log.
All applicable pre-commit hooks passed at commit time; see submission-precommit.log.

parser-dispatch-review-post-pull.zip contains the complete earlier review bundle:
raw benchmark data, scripts and startup settings, environment freezes, patches,
cancellation before/after logs, and twelve full-response equality cases.
Historical draft descriptions and status notes inside that ZIP predate this
submission and the human test run. They are retained as historical evidence.

Performance and cancellation before/after measurements use the earlier base
d9a5e16ca21bc3bbf32c5c544fb714c4d8e6dfa0. Post-pull correctness and lint results
use 6d779a4ff1f8d1e5dd4c7990bb8c314f40b9cba5 plus the unchanged six-file patch.
No performance rerun on the newer base is claimed.

Reproduction: scripts preserve the measured machine's absolute paths. Adjust
those paths to an isolated checkout and uv-managed environment, using the
specified base and patch. Use the raw before/after logs for the exact commands.
The cancellation harness reads HEAD for its baseline: keep HEAD at the stated
base with the patch in the working tree when reproducing the historical run.
The test fixture starts and stops its own Qwen3-0.6B server. The human runner
sets the local CUDA environment and checks source hashes before running pytest.

The synthetic GLM parser experiment is not GLM model inference. The Qwen
serving timings are a small, noisy laptop diagnostic. All observations,
including slower runs and the one-renderer-worker limitation, are retained.
No throughput-neutral result or hard health-check latency guarantee is claimed.

AI assistance was used for implementation, experiments, tests, and documentation.

"""Run the reviewed tests with the existing local GPU environment."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

source = Path('/home/aditya/.cache/vllm-serving/source')
venv = Path('/home/aditya/.cache/vllm-serving/.venv')
output = Path('/mnt/d/vllm/responsiveness-investigation')
repo = Path('/mnt/d/vllm/vllm')
manifest = json.loads((output / 'prototype-source-manifest.json').read_text())
for entry in manifest:
    for root in (source, repo):
        actual = hashlib.sha256((root / entry['path']).read_bytes()).hexdigest()
        if actual != entry['sha256']:
            raise SystemExit(f"Source changed since review: {root / entry['path']}")
env = os.environ.copy()
cuda = venv / 'lib/python3.14/site-packages/nvidia/cu13'
env['PATH'] = f"{venv}/bin:{cuda}/bin:" + env['PATH']
env['CUDA_HOME'] = str(cuda)
env['LIBRARY_PATH'] = f"{cuda}/lib:/usr/lib/wsl/lib"
env['LD_LIBRARY_PATH'] = env['LIBRARY_PATH']
env['VLLM_WORKER_MULTIPROC_METHOD'] = 'spawn'
env['HF_HUB_OFFLINE'] = '1'
command = [str(venv / 'bin/python'), '-m', 'pytest',
           'tests/utils_/test_async_utils.py',
           'tests/entrypoints/openai/chat_completion/test_include_reasoning.py',
           '-q', '--tb=short']
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
log = output / f'human-tests-{stamp}.log'
print('Running:', ' '.join(command), flush=True)
print(f'Log: {log}', flush=True)
print('The previous run took about 2.5 minutes. The fixture starts and stops its own server.', flush=True)
with log.open('w') as handle:
    handle.write('Command: ' + ' '.join(command) + '\n')
    handle.flush()
    result = subprocess.run(command, cwd=source, env=env, stdout=handle, stderr=subprocess.STDOUT)
print('\n'.join(log.read_text().splitlines()[-70:]), flush=True)
print(f'Exit code: {result.returncode}; log: {log}', flush=True)
sys.exit(result.returncode)

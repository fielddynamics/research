"""Run one registered, reproducible experiment and append its outcome."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
FRONTIER = ROOT / "frontier.json"


def commit_json(path, content):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as out:
        json.dump(content, out, indent=2)
        out.write("\n")
    Path(out.name).replace(path)


def run_experiment(experiment_id, frontier):
    experiment = frontier["experiments"][experiment_id]
    now = datetime.now(timezone.utc)
    runs = ROOT/"runs"
    runs.mkdir(exist_ok=True)
    directory = Path(tempfile.mkdtemp(prefix=now.strftime("%Y%m%dT%H%M%SZ")+"-"+experiment_id+"-",dir=runs))
    result_file = directory/"results.json"
    inputs = [experiment["script"], *experiment.get("dependencies",[])]
    hashes = {name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in inputs}
    command = [sys.executable,str(ROOT/experiment["script"]),"--output",str(result_file)]
    metadata = {"experiment":experiment_id,"hypothesis":experiment["hypothesis"],
                "opened_at":now.isoformat(),"upstream_revision":frontier["upstream"]["revision"],
                "input_sha256":hashes,"python_version":sys.version.split()[0],"command":command}
    environment = dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
    try:
        with (directory/"stdout.log").open("w") as stdout, (directory/"stderr.log").open("w") as stderr:
            run = subprocess.run(command,cwd=ROOT,stdout=stdout,stderr=stderr,env=environment,timeout=180)
        metadata["return_code"] = run.returncode
        if run.returncode != 0:
            metadata.update(outcome="failed",diagnostic="Experiment process exited unsuccessfully.")
        else:
            results = json.loads(result_file.read_text())
            if not isinstance(results,dict) or not results:
                raise ValueError("Experiment output must be a nonempty JSON object")
            metadata.update(outcome="verified",result_keys=list(results))
    except subprocess.TimeoutExpired:
        metadata.update(outcome="failed",diagnostic="Experiment reached the 180-second default run budget.")
    except (OSError,ValueError) as error:
        metadata.update(outcome="failed",diagnostic=str(error))
    metadata["closed_at"] = datetime.now(timezone.utc).isoformat()
    commit_json(directory/"run.json",metadata)

    # Individual run folders are the source of truth. The frontier pointer is
    # updated after saving each run so an interrupted run does not erase history.
    current = json.loads(FRONTIER.read_text())
    current["experiments"][experiment_id]["last_run"] = str(directory.relative_to(ROOT))
    current["experiments"][experiment_id]["status"] = metadata["outcome"]
    commit_json(FRONTIER,current)
    print(f"{metadata['outcome']} {directory.relative_to(ROOT)}")
    return metadata["outcome"] == "verified"


if __name__ == "__main__":
    frontier = json.loads(FRONTIER.read_text())
    parser = argparse.ArgumentParser()
    parser.add_argument("experiment",choices=list(frontier["experiments"]),nargs="?")
    args = parser.parse_args()
    experiment_id = args.experiment or next((name for name,exp in frontier["experiments"].items()
                                             if exp["status"] in {"ready","failed"}),None)
    if experiment_id is None:
        print("All registered experiments have verified runs. Review frontier.json for the current research question.")
        sys.exit(0)
    sys.exit(0 if run_experiment(experiment_id,frontier) else 1)

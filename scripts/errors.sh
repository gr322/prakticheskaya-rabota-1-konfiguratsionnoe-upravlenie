set -eu
cd "$(dirname "$0")/.."
if sh run.sh --vfs examples/deep.csv --script examples/invalid.txt --batch; then exit 1; fi
sh run.sh --vfs examples/deep.csv --script examples/invalid.txt

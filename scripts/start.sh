set -eu
cd "$(dirname "$0")/.."
sh run.sh --vfs examples/deep.csv --script examples/basic.txt --batch
sh run.sh --vfs examples/deep.csv --script examples/basic.txt

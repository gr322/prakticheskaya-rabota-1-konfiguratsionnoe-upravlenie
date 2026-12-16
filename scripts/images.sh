set -eu
cd "$(dirname "$0")/.."
for image in minimal files deep
do
    sh run.sh --vfs "examples/$image.csv" --script examples/storage.txt --batch
done

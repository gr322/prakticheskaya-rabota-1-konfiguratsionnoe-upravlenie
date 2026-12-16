set -eu
cd "$(dirname "$0")/.."
sh scripts/images.sh
sh scripts/listings.sh
for script in basic full
do
    sh run.sh --vfs examples/deep.csv --script "examples/$script.txt" --batch
done
for script in invalid commands remove
do
    code=0
    sh run.sh --vfs examples/deep.csv --script "examples/$script.txt" --batch || code=$?
    test "$code" -eq 1
done
python3 -m unittest discover -s tests -v

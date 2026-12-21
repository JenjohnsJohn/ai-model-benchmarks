# ai-model-benchmarks

Compare recorded model outputs against an exact-match baseline.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `report([("yes","yes",2), ("no","maybe",3)])` for 50% accuracy, failure index 1 and five micro-units of cost. The tests score synthetic outputs offline with no paid requests.

## Limitations

Each tuple contains a target, prediction and integer cost in a single chosen currency scaled by one million. Exact matching penalizes paraphrases. Record model and dataset versions alongside the output.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

# Piepowder · Reproducibility exercise

**One record has the right address but a disputed location. Can it support an automatic decision?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/piepowder/tree/a45ca7044b93f348008ceefd9d8095489c87e7b9). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Check the case identifier and competing evidence before calculating the score. Keep disputed and missing observations separate.

**Boundary of the conclusion**
Escalate an unresolved conflict for human review.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/piepowder/blob/a45ca7044b93f348008ceefd9d8095489c87e7b9/README.md)
- [docs/mathematics.md](https://github.com/Albertito-AI/piepowder/blob/a45ca7044b93f348008ceefd9d8095489c87e7b9/docs/mathematics.md)
- [docs/integration.md](https://github.com/Albertito-AI/piepowder/blob/a45ca7044b93f348008ceefd9d8095489c87e7b9/docs/integration.md)
- [docs/validation.md](https://github.com/Albertito-AI/piepowder/blob/a45ca7044b93f348008ceefd9d8095489c87e7b9/docs/validation.md)

## Compare the workflow

Apply one fictional acceptance threshold with disputed records included, excluded and unresolved.

Use [Camunda DMN tables](https://docs.camunda.io/docs/components/modeler/dmn/decision-table/) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Agreement with the prespecified table, including abstentions at boundary cases.
- **Scope** Use the same denominator and dispute rule in each run.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
4078629b216402add13e17a93cb7fca3fe3bf4f6cb87f68218698a371ee4e058  README.md
181c193b3a61e2b40f83becb60c4fad65ff089ce9ab907c45dbff6fc0a69db2a  docs/mathematics.md
c915f17be154f1ece4d56b6bce5ad56217a2cd75205dbf77214813afe13ff441  docs/integration.md
53292f257e417077c7b70694cc46fdbed5d45127423d3b73baa393b46892e320  docs/validation.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.

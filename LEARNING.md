# Can 972 correct results clear a 98% threshold?

**Piepowder · A 12-minute exercise in specifying an acceptance test.** The sample, threshold and parties are fictional. All calculations can be done on paper.

A supplier returns 1,000 results. The [case records](examples/README.md) list 972 correct, 11 incorrect and 17 flagged. The target is at least 98% accuracy, with at most 2% flagged. Before you calculate, write down which records you would count in the denominator and why.

## Work both readings

First check the flags. Seventeen in 1,000 is 1.7%, within the stated limit. The accuracy question remains.

| Rule | Fraction | Test without rounding | Accuracy condition |
| --- | --- | --- | --- |
| Count all results | 972 / 1,000 | 97,200 < 98,000 | Fails |
| Exclude flagged results | 972 / 983 | 97,200 ≥ 96,334 | Passes |

The third column multiplies the number correct by 100 and the chosen denominator by 98. This preserves the exact comparison. Read the [six recorded outcomes](docs/demo/README.md). With the denominator unspecified, the quality result stays `UNKNOWN`. The choice changes who bears the risk of a flagged item.

## Set a boundary case

1. Keep 17 flagged and the exclusion rule. How many of the 972 correct results could be reclassified as incorrect before the first failure?
2. Suppose the count itself is contested. Would specifying the denominator settle the question?
3. Write one sentence that fixes the denominator and keeps a separate safeguard against excessive flags.

<details>
<summary>Compare your answer</summary>

1. The minimum is 964 correct because 98% of 983 is 963.34. Eight reclassifications still pass. The ninth leaves 963 and fails.
2. No. The [recorded results](docs/demo/recorded-run.json) distinguish a contested sample from an explicit numerical failure. A missing sample also leaves quality unresolved.
3. One possible training rule is “At least 98% of all unflagged results must be correct, and flagged results may comprise at most 2% of the entire sample.” A fuller specification should say who can flag a result and how a disputed count will be examined.

</details>

The checks work from supplied assertions. They cannot authenticate the sample or authorise payment. Follow the [mathematical notes](docs/mathematics.md) for further limits on what the numbers establish.

# DAO Sybil resilience under square-root voting

How many equal identities would the largest wallet backing the runner-up need to reverse a square-root result? The December 10, 2026 Arbitrum recovery gives these thresholds for the four proposals whose winners changed under square-root weighting.

| Proposal | Square-root runner-up | Gap G | Wallet weight W | Minimum identities | Recovery |
|---|---|---:|---:|---:|---|
| Grants Milestone 1 | For | 4,161.20 | 4,272.48 | 4 | Provisional |
| ACryptoS LTIPP | Against | 6,258.36 | 4,030.42 | 7 | Passed |
| Arbitrum Coalition | Do Not Fund The Coalition | 73,500.89 | 5,192.48 | 230 | Passed |
| Security Enhancement | Against | 110,845.94 | 3,834.53 | 895 | Passed |

Security Enhancement changed from 894 to **895** with the updated gap. ACryptoS now has all 65,803 expected records and retains the corrected threshold of seven. Grants has 49,535 recovered records against 49,531 expected. Its discrepancy remains unresolved.

![Equal-split boundaries and four Arbitrum outcomes](empirical_reversal_thresholds_k_boundary_phase_space.png)

## Reproduce the calculation

Use Python 3.9+ from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 -m unittest
python3 run_sybil_pipeline.py
```

The script checks all 15 thresholds in [the aggregate input](square_root.csv) and plots the four winner changes. The table rounds for display. Calculations use the full exported decimals. The [Arbitrum pipeline](https://github.com/thetarocks/arbitrum-quadratic-voting-simulation) produces the same file from recovered ballots. To check a new run, pass `--input ../arbitrum-quadratic-voting-simulation/governance_frontier/square_root.csv --output updated.png`. Raw wallet-level ballots are excluded.

## Strict reversal

The runner-up tally already includes the wallet’s unsplit weight W. Splitting a fixed budget equally across k identities increases that contribution to √k W. To overcome the winner’s lead G, the gain must satisfy `(√k − 1) W > G`. The minimum total identity count is `floor((1 + G/W)²) + 1`. Equality produces a tie.

The runner-up calculation uses the largest wallet on that choice. The separate `global_k` column minimizes over all losing choices. These are mathematical thresholds under fixed choices and costless equal splitting. They provide no evidence of observed attacks or real-world feasibility.

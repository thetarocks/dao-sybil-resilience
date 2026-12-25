# DAO Sybil resilience — equal-split phase boundaries

## Run locally in 2 commands

From a cloned checkout with Python 3.9+:

```sh
python3 -m pip install -r requirements.txt
MPLBACKEND=Agg python3 run_sybil_pipeline.py
```

This writes `empirical_reversal_thresholds_k_boundary_phase_space.png` using four hard-coded summary pairs. It does not fetch or reconstruct raw ballots.

## What the model asks

How much extra square-root voting weight can one fixed token budget obtain by splitting equally across identities? With unsplit weight W and k wallets, total weight is sqrt(k) W. Against an opposing lead G that already includes the attacker's original losing-side vote, strict reversal requires `(sqrt(k) - 1) W > G`. The minimum integer split is `floor((1 + G/W)^2) + 1`.

The December 10, 2026 ballot recovery gives strict reversal thresholds of **4, 7, 230 and 895 total identities** for Grants Milestone 1 (provisional), ACryptoS LTIPP, Arbitrum Coalition and Security Enhancement Fund, respectively. Equality is a tie. The count includes the original identity.

For Security Enhancement Fund, 50,737 recovered records give W = 3834.5311726363047 and G = 110845.93915836203. Substituting these values into the formula above gives **895** for both the runner-up and the minimum across losing choices.

The plotting script and figure in the November release use earlier inputs. See [the December recalculation](https://github.com/thetarocks/dao-sybil-resilience/pull/1) for updated data, code and checks. The corrected figures above supersede the November results.

## Data, scope and architecture

`DATA` in `run_sybil_pipeline.py` supplies W/G summary pairs → NumPy generates boundary lines → pandas organizes labels → Matplotlib renders the phase plot. Complete raw ballots and a ballot-level derivation of those four summary pairs are not committed, so their empirical provenance cannot be independently reconstructed from this repository alone.

This is an analytical follow-on to the [Arbitrum governance preprint on SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7103878), which studies fixed-vote reweighting. The plot is not a replication of that paper and is not evidence of an observed attack. It omits identity costs, eligibility requirements, delegation and voter responses.

Try the [interactive preview](https://yourcatalyst.in/#research), read the [technical companion](https://yourcatalyst.in/artifacts/sybil-technical-note.pdf), or inspect the [versioned boundary evidence](https://yourcatalyst.in/evidence/sybil-boundaries.json).

The [collection pipeline](https://github.com/thetarocks/arbitrum-quadratic-voting-simulation) is separate. The [main portfolio](https://github.com/thetarocks/catalyst-lab) holds the browser implementation, test suite and project-hosted technical notes. No delegate endorsement or observed exploitation is claimed.


## Empirical correction (November 29, 2026)

The ACryptoS LTIPP result was recalculated using the actual
square-root-weighted runner-up, Against, rather than Abstain.

The corrected runner-up-specific reversal threshold is 7,
rather than 25.

The verification recovered 65,792 of 65,803 voting records,
with approximately 0.1101 units of voting power unrecovered.
The reported threshold is robust to this missing weight
under the stated model assumptions.

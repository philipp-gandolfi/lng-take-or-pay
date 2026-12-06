# lng-take-or-pay

[![tests](https://github.com/philipp-gandolfi/lng-take-or-pay/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/lng-take-or-pay/actions/workflows/tests.yml)

**Long-term LNG contracts helped finance export plants on the Gulf Coast because buyers owe a fixed fee even for cargoes they cancel. lng-take-or-pay turns that structure into a small tested model: what the buyer pays, when it still lifts a cargo, and what the seller keeps.**

Independent open-source project. Not affiliated with or endorsed by any LNG developer, buyer or trading platform. All parameters are inputs; the demo values are invented and are not published contract terms.

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · standard library at runtime

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/lng-take-or-pay?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `lng-top demo`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/lng-take-or-pay
cd lng-take-or-pay
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
lng-top demo
```

## What you will see

```text
MODEL terms: 24 cargoes of 3,500,000 MMBtu, price 1.2 x hub + $2.5/MMBtu fixed; hub $3.0
 Destination  Lifts?  Delivered      Buyer pays  Fee on cancelled   Seller margin
        9.00     yes         24     512,400,000                 0     222,600,000
        5.00     yes         24     512,400,000                 0     222,600,000
        4.00      no          0     210,000,000       210,000,000     210,000,000
The fixed fee is paid in every row: cancellation risk sits with the buyer.
Not modeled: construction delay and cost overrun, which stay with the developer.
```

## The problem

"Exports are good" and "exports raise prices" are both said about LNG without saying who carries which risk. The contract structure answers part of it: with a fixed fee owed for every contracted cargo, the buyer carries the cancellation risk, while construction delays and cost overruns stay with the developer.

## What it does

- `Terms`: cargoes per year, MMBtu per cargo, a hub multiplier for the variable price and a fixed fee per MMBtu.
- `settle(...)`: for a year with some cargoes cancelled, what the buyer pays (fixed fee on every contracted cargo plus the variable price on delivered ones), the fee owed on cancelled cargoes, and the seller's margin after buying feedgas.
- `buyer_lifts(...)`: since the fixed fee is owed either way, the buyer lifts a cargo when the destination price covers the variable price plus shipping and regasification.

Property tests check that the seller's fixed-fee revenue does not depend on cancellations. `lng-top demo` settles one invented year under three destination prices.

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

## Status: alpha

A teaching model: one buyer, one year, one hub price, no shipping market, no make-up rights, no force majeure and no construction risk. Real contracts differ in many terms; nothing here describes a specific contract.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/lng-take-or-pay`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).

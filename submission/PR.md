Title: feat(community): add shadow-first, a breakout that buys only after its paper twin loses

## What and why

Adds `examples/community/QuyTu9868-shadow-first/`, a C# community strategy.

A 24/12 bar channel breakout on BTCUSDT 1h paper trades every signal. A real order is sent only after the paper trades have lost three times in a row. The question is whether a signal that follows a run of failed breakouts is better than an average one.

**It loses money.** January 2024 to November 2026, after 0.1% fees: -18.24%, 24.97% max drawdown, 143 trades. Without the filter the same base strategy lost 9.11% before hitting the 25% drawdown stop in October 2024, and 52.10% with the stop removed. The smaller loss comes mostly from trading less. The per trade difference between signals taken and skipped is not statistically significant (t = 0.85), so this is not evidence that the filter works.

Data is Binance public spot klines, checksummed file by file. The instrument definition is written by hand. Engine commit `0cc833d`.

Code and text were written with AI assistance (Claude Code).

## Tests

- `ShadowFirstTests`: 3 tests with fill prices worked out by hand. Unfiltered real fills match the paper prices; the filter takes only the signal after a paper loss; no order with too few losses. A stop gapped through at the open is not covered.
- Rerun from a clean clone following the README: identical results apart from wall clock fields.
- Full `dotnet test` with this directory present: 7913 passed, 0 failed, 24 skipped. The strategy tests are outside the solution and run separately.

- [x] New behaviour is covered by tests, or a bug fix comes with a test that fails without it
- [x] `dotnet build` is clean and `dotnet test` passes locally
- [ ] Not applicable (documentation, comments, build scripts only), because:

## Checklist

- [x] Deterministic event ordering is preserved (tradingRuntime, engines, clock, matching)
- [x] No `double`/`float` arithmetic on prices, quantities or balances
- [ ] Public contract or architectural change has a note under `docs/design/` (no such change)
- [ ] New dependencies are in `Directory.Packages.props` and `THIRD-PARTY-NOTICES.md` (no new dependencies)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_0185zZiUdzPTNfXjm5YqZG1Q

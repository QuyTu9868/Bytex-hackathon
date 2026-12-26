Title: Run report: Ubuntu 24.04 cloud VM, build and EMA backtest pass, Binance and Bybit blocked by location

**Operating system and version**
Ubuntu 24.04.5 LTS, kernel 6.18.44, cloud VM (4 vCPU, 15 GiB)

**.NET SDK version**
10.0.116 (installed with `apt-get install dotnet-sdk-10.0`)

**Quick start and EMA backtest**
Fresh clone at `0cc833d`, 26 December 2026.
`dotnet build`: passed, 0 warnings, 0 errors.
`dotnet run --project examples/Bytex.Examples -- backtest-ema-cross`: passed.
5000 iterations, 178 orders, 86 positions, win rate 22.1%, PnL -2,966.38 USDT (-0.30%), fees 4,544.11 USDT, max drawdown 3,103.48 USDT (0.31%).

**Live venue results**
`BYTEX_LIVE_VENUE_TESTS=1 dotnet test tests/Bytex.Adapters.Tests --filter "FullyQualifiedName~Live"`: 72 tests, 60 passed, 12 failed.

- Passed: Bitget, Gate, Hyperliquid, Kraken, KuCoin, OKX.
- Failed, Binance (spot, USD-M, COIN-M): `VenueHttpException`, HTTP 451, "Service unavailable from a restricted location".
- Failed, Bybit (spot, linear, inverse): `VenueHttpException`, HTTP 403, "The Amazon CloudFront distribution is configured to block access from your country".

Both failures are the exchange refusing this VM's location. They say nothing about whether the adapters work.

**Live venue test log**
Attached: `live.log`.

**What worked, what broke, and what was unclear?**
Worked: build and example backtest on the first try; the example needs no data or account. Six exchanges passed the live check.
Broke: Binance and Bybit, for the reason above. The VM's network also blocked the exchange hosts by default, so I allowed them before running the check.
Unclear: a location block shows up as ordinary test failures. A skip with the reason, or a note in the form, would separate it from a real adapter problem. The EMA example also prints many info lines before the summary.

**Did you use AI during this run?**
Yes. Claude Code (an AI agent) ran every command on the cloud VM and drafted this report.

**Your first ten minutes in Bytex Studio**
Not tried.

⍝ Black-Scholes-Merton, Black-76, binary options, and option structures in native BasedPL (BPL).

[BlackScholesCall: Black_76Call: BinaryCall:] ← •load "./call.bpl"
[BlackScholesPut: Black_76Put: BinaryPut:] ← •load "./put.bpl"
[BlackScholesStraddleLong: BlackScholesStraddleShort:] ← •load "./straddle.bpl"
[BlackScholesStrangleLong: BlackScholesStrangleShort:] ← •load "./strangle.bpl"
[BlackScholesBullSpread: BlackScholesBearSpread: BlackScholesCalendarCallSpread: BlackScholesCalendarPutSpread:] ← •load "./spread.bpl"
[BlackScholesButterflyLong: BlackScholesButterflyShort:] ← •load "./butterfly.bpl"
[BlackScholesIronButterflyLong: BlackScholesIronButterflyShort:] ← •load "./iron_butterfly.bpl"
[BlackScholesIronCondorLong: BlackScholesIronCondorShort:] ← •load "./iron_condor.bpl"

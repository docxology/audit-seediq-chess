# How to read the 41 research cases

[Source edition](sources/game-over-v1.0/) · [Audit method](audit-method.md) · [Exact issue snapshot](issues/README.md)

Table A1 on pp. 56–58 counts topics. The authors explicitly permit shared examples, identify established mechanisms in §19, and offer controlled evaluation on p. 55. Those qualifications govern the reading below. A mathematical check can pass even when generation, independence, resource use and hardware remain unverified. Each row assesses the specified anchor. Only the rows with explicit calculations or linked tests claim a recomputation.

| A1 | Example and assumptions | Scope or follow-up |
|---|---|---|
| 01 | Chess. KRK checks through both optimal first replies. KQK and KPK also agree with the [pinned tables](issues/065.md). | Which two bounds use the same adjudication policy? [#2](issues/002.md)–[#7](issues/007.md), [#46](issues/046.md) |
| 02 | Dice. Roll gives −1+10/6+(5/6)(.9)V. Contractive slope .75 gives V=8/3, above stopping. | Applies to the reset model in Fig. 32B, separate from backgammon. |
| 03 | Kuhn. The control matches −1/18. | Both exact best-response bounds agree. Run attribution remains separate. [#18](issues/018.md) |
| 04 | Dilemma. Against either action defection gains 2 or 1. Mutual cooperation pays 3 instead of 1 each. | Static conflict established. No unique repeated outcome follows. [#22](issues/022.md) |
| 05 | Grim trigger. Cooperation pays 3/(1−δ), deviation 5+δ/(1−δ). Equality at .5. | Shared memory matters in a changing population. [#31](issues/031.md) |
| 06 | Majority. Symmetry and efficiency give thirds. | Every pair can block under transferable worth. [#63](issues/063.md) |
| 07 | Second-price auction. Holding the highest rival bid fixed gives a threshold independent of one’s own bid. | Weak truthfulness for private values. A tie can leave multiple best bids. |
| 08 | Hawk–Dove. Fig. 34 drift has sign of 2−3x in the interior. | Boundary states remain fixed, explicitly recognized. |
| 09 | Braess. The unit-demand reconstruction yields delays 2 and 3/2. | Which edge functions apply? Same case as 23. [#27](issues/027.md) |
| 10 | Population split. Identical latency x on two unit-demand routes gives half each by equal costs. | Fig. 36C explicitly gives density costs. The stated unit split passes. |
| 11 | Pursuit. Initial gap 6 divided by closing speed 2−1 gives 6. | Collinear straight flight illustration. Check geometry and strategies for other domains. |
| 12 | Tiger. Ladder rule holds at defaults. | Lower limit rounds outward slightly. Joint variation requires separate inequalities. [#17](issues/017.md), [#51](issues/051.md) |
| 13 | Patrol. With symmetric unit protection, min(p,1−p) peaks at half. | Test when realization becomes observable. [#32](issues/032.md) |
| 14 | First price. Against two uniform rivals bidding 2v/3, mimicking type t yields (v−2t/3)t², maximized at t=v. | Assumes independent uniform unit values and risk neutrality. See [lower endpoint](issues/073.md). |
| 15 | Signaling. Wage premium between the two costs supports the incentive inequalities. | Specify beliefs and ties to certify a separating equilibrium. [#34](issues/034.md) |
| 16 | Bargaining. Symmetric unit surplus and equal disagreement give half. Alternating offers give 1/(1+.9)=10/19. | Preserve move order and common discount assumptions. |
| 17 | Public goods. Private marginal return .4−1 is negative. Adding nine weighted benefits gives threshold 1/6. | Boundary indifference is explicit. Compare coefficients in like units. [#22](issues/022.md), [#35](issues/035.md) |
| 18 | Cournot. With n=3, q=90/(n+1)=22.5 and price 32.5. | Fig. 26 uses two firms and q=30. Both are consistent. See [equilibrium versus security](issues/075.md). |
| 19 | Matching. Both xyz and yxz pass exhaustive blocking-pair tests. | Name proposer for deterministic reproduction. [#62](issues/062.md) |
| 20 | Voting. All three pairwise majorities hold. | A cycle does not specify the best feasible mechanism. [#60](issues/060.md) |
| 21 | Bell games. Ideal probabilities agree with standard controls. | Check predicate, inputs, isolation and trial accounting for realization. [#12](issues/012.md)–[#14](issues/014.md), [#39](issues/039.md) |
| 22 | Mean payoff. A value of 2 is listed. | Check graph, reward timing, initial state and opposing strategy bounds. [#41](issues/041.md) |
| 23 | Braess ratio. 2/(3/2)=4/3 in the reconstructed model. | Count once when measuring independent trials. See 09. |
| 24 | Inverse design. Rectangular tic-tac-toe and reduced chess supply checkable examples. | Specify rule family, signed full-board result and root certificate. [#5](issues/005.md)–[#6](issues/006.md), [#53](issues/053.md), [#59](issues/059.md) |
| 25 | Multi-agent learning. An equilibrium condition describes a target. | Give update law, initialization, error measure and trajectories for convergence. [#41](issues/041.md) |
| 26 | Rock–paper–scissors. Uniform mixing equalizes all pure replies at zero under symmetric ±1 scoring. | A reference value gives no run attribution. |
| 27 | Chicken. Two payoff summaries supplied. | Need payoff matrix and joint probabilities to test obedience. [#25](issues/025.md) and [signal privacy](issues/066.md) |
| 28 | Potential games. Unilateral deviations admit a potential under standard finite congestion assumptions. | Distinguish atomic potential, continuous routing and synchronous updates. [#21](issues/021.md), [#23](issues/023.md), [mixed welfare](issues/068.md) |
| 29 | Stackelberg. Follower (90−q)/2 implies leader profit q(90−q)/2 at q=45, hence 1012.5 versus 900. | Same demand as case 18, different number and order of movers. |
| 30 | Blotto. Symmetric constant-sum game has value 1/2 assuming minimax equality. | To test a strategy require allocation law and best-response bound. |
| 31 | All-pay. Two identical unit-value bidders mixing uniformly each spend half in expectation. | Illustrative completion only. Identify the actual contest, prize and tie rules for reproduction. |
| 32 | Global games. A threshold condition is listed. | Need prior, noise, payoffs and uniqueness argument. [#41](issues/041.md) |
| 33 | Agency. Participation and incentive compatibility constrain a contract. | State outcome probabilities, utility and competing contracts to check second-best optimality. [#41](issues/041.md) |
| 34 | Secretary. In the standard random-order limit, −x log x peaks at 1/e. | Asymptotic result, no exact finite cutoff inferred. |
| 35 | Centipede. Last mover prefers 4 to 3. Earlier active players then prefer 3 to 2, 2 to 1 and 1 to 0. | Backward induction passes under stated payoffs. |
| 36 | Markov games. Discounted zero-sum value update contracts. | Retain game class, discount and operator. [#33](issues/033.md) |
| 37 | Inspection. A mixing probability .20 is reported. | Show both indifference equations and feasible probabilities. [#41](issues/041.md) |
| 38 | Division. The two named procedures fit the stated nonatomic additive setting. | To audit an allocation supply valuations, cuts and all envy comparisons. |
| 39 | Bandits. Standard index rule is appropriate for rested discounted arms. | Explicitly freeze idle states. [#61](issues/061.md) |
| 40 | Bertrand. At cost 10 each earns zero. Raising price loses demand and lowering sells at a loss. | Identical goods, unconstrained capacity, continuous prices. |
| 41 | Strategic complements. Extremal equilibria are a structural conclusion. | Check lattice, regularity and monotonicity before claiming a concrete extremum or convergence. |

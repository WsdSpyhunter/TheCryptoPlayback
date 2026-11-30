"""More Learn explainers. Same rules as learn.py: how a measure works, never a price call."""

EXTRA = [
    {
        "slug": "what-is-a-crypto-liquidation",
        "title": "What Is a Crypto Liquidation? A Plain-English Guide",
        "seo_title": "What Is a Crypto Liquidation? Plain-English Guide",
        "desc": "What a crypto liquidation is, how leverage leads to forced closeouts, the difference between long and short liquidations, and what big liquidation numbers tell you.",
        "kicker": "Learn · Derivatives",
        "intro": "A liquidation is what happens when an exchange force-closes a leveraged trade because the trader can no longer cover the losses. Big liquidation numbers show how stretched positioning was before a sharp move.",
        "indicator": ("liquidations.html", "See the live Bitcoin liquidations reading"),
        "sections": [
            ("How leverage leads to liquidation",
             "<p>Leverage lets a trader control a position larger than the money they put up. The money they put up is called margin or collateral. If a trader posts $1,000 and opens a $10,000 position, that is 10x leverage.</p>"
             "<p>The exchange needs the collateral to cover any loss. If price moves against the trader far enough, the collateral is nearly used up. At that point the exchange closes the position automatically, whether the trader wants it closed or not. The price where that happens is the liquidation price. The higher the leverage, the closer that price sits to where the trade started.</p>"),
            ("Long and short liquidations",
             "<ul><li><strong>Long liquidation:</strong> a trader who bet on a rise is forced out because price fell. Closing a long means selling, so long liquidations add selling pressure.</li>"
             "<li><strong>Short liquidation:</strong> a trader who bet on a fall is forced out because price rose. Closing a short means buying, so short liquidations add buying pressure. A burst of these is often called a short squeeze.</li></ul>"),
            ("Why liquidations can snowball",
             "<p>Forced closeouts are market orders, so they push price in the same direction as the move that triggered them. That pushes more traders past their own liquidation prices, which triggers more closeouts. This chain reaction is called a liquidation cascade, and it is why price can move very fast in a short time when leverage is crowded.</p>"),
            ("What a big liquidation number tells you",
             "<p>A large total on one side tells you that many leveraged traders were leaning the same way and were wrong, at least for now. A balanced or quiet reading tells you there was little forced activity. It describes what already happened. It does not say which way price goes next, and a cascade can end as quickly as it began.</p>"),
            ("How we show it",
             "<p>The Crypto Playback reads the most recent 100 filled liquidation events for Bitcoin's perpetual swap on OKX and splits their dollar value into long-side and short-side. If one side is 65% or more of the total, it is labeled Dominant. Otherwise it reads Balanced, or Quiet if there were none. Because it is a fixed count of events, the time window stretches in quiet markets and shrinks in busy ones. It covers one exchange, not the whole market, so treat it as a representative sample.</p>"),
        ],
        "faq": [
            ("Do liquidations cause price moves?", "They can amplify them. A forced closeout is a market order, so a wave of long liquidations adds selling and a wave of short liquidations adds buying, which can extend the move that triggered them."),
            ("What is a liquidation price?", "It is the price at which an exchange automatically closes a leveraged position because the trader's collateral no longer covers the losses. Higher leverage puts it closer to the entry price."),
            ("Is a big liquidation number a buy or sell signal?", "No. It is a record of forced selling or buying that has already happened, not a forecast."),
            ("Can you get liquidated without using leverage?", "Not on a plain spot purchase. Liquidation applies to borrowed or margin positions, such as perpetual futures and margin loans."),
        ],
        "related": ["leverage-heat.html", "fear-greed-index.html", "macro-risk.html"],
    },
    {
        "slug": "crypto-fear-and-greed-index",
        "title": "The Crypto Fear & Greed Index Explained",
        "seo_title": "Crypto Fear & Greed Index Explained: How to Read It",
        "desc": "How the crypto Fear & Greed Index works, what each score from Extreme Fear to Extreme Greed means, what goes into it, and why it is a mood gauge, not a forecast.",
        "kicker": "Learn · Sentiment",
        "intro": "The Crypto Fear & Greed Index turns the market's mood into one number from 0 to 100. Low means traders are fearful, high means they are greedy. It is a quick read on emotion, not a prediction of price.",
        "indicator": ("fear-greed-index.html", "See today's live Fear & Greed Index"),
        "sections": [
            ("What the number means",
             "<ul><li><strong>0 to 24, Extreme Fear:</strong> investors are very worried and selling pressure is high.</li>"
             "<li><strong>25 to 49, Fear:</strong> caution outweighs confidence.</li>"
             "<li><strong>50, Neutral:</strong> neither side is clearly in control.</li>"
             "<li><strong>51 to 74, Greed:</strong> buyers are confident and chasing gains.</li>"
             "<li><strong>75 to 100, Extreme Greed:</strong> optimism is stretched and the market can be overheated.</li></ul>"),
            ("What goes into it",
             "<p>The index published by Alternative.me blends several inputs into one score: price volatility, market momentum and trading volume, social media activity, Bitcoin's share of the total crypto market, and search trends. Combining them is meant to capture how people are behaving, not just where price is.</p>"),
            ("How people use it",
             "<p>The idea behind the index is that emotion can push markets to extremes. Extreme fear can show up when selling feels panicked, and extreme greed when buying feels reckless. Some people watch for those extremes as a sign the mood has stretched.</p>"
             "<p>That is a way of reading the market's temperature. It is not a timing tool. Fear can stay extreme through a long decline, and greed can last through a long rally.</p>"),
            ("Limits to keep in mind",
             "<ul><li>It updates once a day, so it can trail fast moves.</li>"
             "<li>It is a blend of inputs, so a high or low number can come from different causes on different days.</li>"
             "<li>It describes Bitcoin-led crypto sentiment as a whole, not any single coin.</li></ul>"),
            ("How we show it",
             "<p>The Crypto Playback displays Alternative.me's published reading and checks for a new one every 15 minutes. We keep a history of recent readings, and the index also feeds our Risk Radar and Signal Confluence. We do not calculate the index ourselves.</p>"),
        ],
        "faq": [
            ("What is a good Fear & Greed Index number?", "There is no good or bad number. It describes mood. Lower scores mean more fear and higher scores mean more greed."),
            ("Who makes the crypto Fear & Greed Index?", "The version we show is published by Alternative.me. Other sites and exchanges make similar indexes with different inputs."),
            ("How often does the index update?", "The published reading updates daily. We check for a new one every 15 minutes."),
            ("Does Extreme Fear mean it is time to buy?", "No. Extreme readings show the market's mood, not what comes next. Treat the index as context, not a trading signal."),
        ],
        "related": ["fear-greed-index.html", "risk-radar.html", "market-breadth.html"],
    },
    {
        "slug": "golden-cross-and-death-cross",
        "title": "Golden Cross and Death Cross Explained",
        "seo_title": "Golden Cross and Death Cross Explained for Bitcoin",
        "desc": "What a golden cross and a death cross are, how the 50-day and 200-day moving averages work, how traders read them for Bitcoin, and why they are lagging signals.",
        "kicker": "Learn · Trend",
        "intro": "A golden cross and a death cross are two of the best-known trend signals. Both come from comparing Bitcoin's 50-day and 200-day average prices. They show where the trend has been, not where it is going.",
        "indicator": ("playback-lab.html#trend", "See Bitcoin's live trend and moving averages in the Playback Lab"),
        "sections": [
            ("What a moving average is",
             "<p>A moving average smooths out daily noise by averaging the price over a set number of days. The 50-day average covers about the last two months and reacts fairly quickly. The 200-day average covers about the last nine months and moves slowly. Traders often treat the 200-day as a long-term trend line.</p>"),
            ("Golden cross and death cross",
             "<ul><li><strong>Golden cross:</strong> the 50-day average rises above the 200-day average. Recent prices have been strong enough to pull the shorter average above the longer one.</li>"
             "<li><strong>Death cross:</strong> the 50-day average falls below the 200-day average. Recent prices have been weak enough to drag the shorter average beneath the longer one.</li></ul>"
             "<p>The names sound dramatic, but each one is just a crossing of two averages.</p>"),
            ("How traders read them",
             "<p>A golden cross is usually read as a sign that an uptrend has been confirmed, and a death cross as a sign that a downtrend has been confirmed. Many traders also look at whether price is above or below the 200-day average on its own, since that line is widely watched.</p>"),
            ("Why they are lagging signals",
             "<p>Because both averages are built from past prices, a cross only appears after a trend has already been underway for weeks. By the time it shows up, a big part of the move may be over. Crosses can also reverse quickly in choppy markets and give false signals, with the averages crossing back soon after.</p>"
             "<p>That makes them useful for describing the trend you are in, and a poor tool for timing entries and exits.</p>"),
            ("How we show it",
             "<p>The Bitcoin Trend and Volatility reading in the Playback Lab tracks where price sits against its 50-day and 200-day averages, whether the 50-day is above or below the 200-day, and how many days ago the last cross happened. It scores the setup from 0 to 3, where 3 is an uptrend, 0 is a downtrend and 1 to 2 is a mixed picture. It also shows realized volatility. These are descriptions of the current trend, not predictions.</p>"),
        ],
        "faq": [
            ("Is a golden cross bullish?", "It is generally read as bullish, because it shows recent prices have risen above the longer-term average. But it lags price and can give false signals, so it does not guarantee further gains."),
            ("Is a death cross bearish?", "It is generally read as bearish for the same reason in reverse. It confirms weakness that has already happened, and markets sometimes recover soon after one appears."),
            ("What is the difference between the 50-day and 200-day moving average?", "The 50-day averages roughly the last two months of prices and reacts faster. The 200-day averages roughly the last nine months and shows the longer-term trend."),
            ("How often do golden crosses happen?", "Not often. Because they need the slow 200-day average to be overtaken, a few can occur across years of Bitcoin history, and the exact count depends on the data used."),
        ],
        "related": ["fear-greed-index.html", "market-breadth.html", "macro-risk.html"],
    },
    {
        "slug": "bitcoin-etf-flows",
        "title": "What Are Bitcoin ETF Flows? A Plain-English Guide",
        "seo_title": "What Are Bitcoin ETF Flows? Plain-English Guide",
        "desc": "What Bitcoin ETF flows are, how creations and redemptions drive them, why inflows and outflows matter, and how to read streaks and cumulative totals without overreading them.",
        "kicker": "Learn · Institutional",
        "intro": "Bitcoin ETF flows measure how much money moved into or out of US spot Bitcoin funds on a given day. They are one of the clearest public views of demand coming through traditional investment accounts.",
        "indicator": ("etf-flow.html", "See the latest Bitcoin ETF flow reading"),
        "sections": [
            ("What a spot Bitcoin ETF is",
             "<p>A spot Bitcoin ETF is a fund that holds real Bitcoin and trades on a stock exchange. It lets people buy exposure to Bitcoin through an ordinary brokerage account, without handling the coins themselves.</p>"),
            ("How flows are measured",
             "<p>When more people want shares of a fund, the fund creates new shares and buys more Bitcoin to back them. When more people sell, shares are redeemed and Bitcoin is released. Net flow is the dollar value of shares created minus shares redeemed across the funds for a day. Positive net flow is an inflow, negative is an outflow.</p>"),
            ("Why people watch them",
             "<p>Flows show whether investors using these funds are adding or reducing Bitcoin exposure. A run of inflows means steady net buying through the funds. A run of outflows means steady net selling. Totals over several days, such as 3, 7 or 30 days, smooth out one-off swings.</p>"),
            ("How to read them carefully",
             "<ul><li><strong>One day is noisy.</strong> A single large day tells you less than a pattern across weeks.</li>"
             "<li><strong>Flows follow price as well as lead it.</strong> Investors often add after rallies and sell after drops.</li>"
             "<li><strong>Data can lag.</strong> Fund providers report on slightly different schedules, so a day can be revised.</li>"
             "<li><strong>It covers US spot funds only.</strong> It does not include other ways people buy Bitcoin.</li></ul>"),
            ("How we show it",
             "<p>The Crypto Playback uses SoSoValue's total net flow across US spot Bitcoin ETFs, then calculates the latest day, rolling totals, the current inflow or outflow streak, and a momentum reading that compares the 7-day average with the 30-day average. A 0 to 100 Flow Pressure score blends today's flow with the past week's total. We also cross-check part of the data against an independent source. It measures fund buying and selling, not a price call.</p>"),
        ],
        "faq": [
            ("What does an ETF outflow mean for Bitcoin?", "It means more shares were redeemed than created that day, so the funds sold Bitcoin on net. A single day does not decide the trend, and outflows have happened in both rising and falling markets."),
            ("Are ETF inflows good for the Bitcoin price?", "Inflows mean net buying through the funds, which adds demand. They do not guarantee a price rise, since other buyers and sellers matter too."),
            ("Where does the ETF flow data come from?", "We use SoSoValue's aggregate daily flow for US spot Bitcoin ETFs and cross-check part of it against an independent source."),
            ("How often are ETF flows updated?", "Flows are reported once per US trading day, and we check for updates several times a day."),
        ],
        "related": ["stablecoin-liquidity.html", "macro-risk.html", "fear-greed-index.html"],
    },
    {
        "slug": "stablecoin-supply",
        "title": "What Is Stablecoin Supply and Why Does It Matter?",
        "seo_title": "Stablecoin Supply Explained: Why It Matters for Crypto",
        "desc": "What stablecoin supply is, why analysts treat it as crypto's dry powder, what an expanding or shrinking supply can tell you, and what it can't.",
        "kicker": "Learn · Liquidity",
        "intro": "Stablecoins such as USDT and USDC are crypto's digital dollars. Their total supply is a rough gauge of how much cash is sitting inside the crypto market, ready to be used.",
        "indicator": ("stablecoin-liquidity.html", "See the live stablecoin supply reading"),
        "sections": [
            ("What a stablecoin is",
             "<p>A stablecoin is a crypto token designed to hold a steady value, usually one US dollar. People use them to move money quickly, to park funds between trades and as a base currency for buying other tokens. The largest are USDT and USDC.</p>"),
            ("Why supply is called dry powder",
             "<p>New stablecoins are created when people deposit dollars with the issuer. Those coins can then be used to buy other crypto. So a larger supply means more cash is waiting inside the ecosystem, and a shrinking supply means cash is leaving it. Price charts alone do not show that.</p>"),
            ("Expanding versus contracting",
             "<ul><li><strong>Expanding supply:</strong> more stablecoins now than a week ago. More capital has entered crypto.</li>"
             "<li><strong>Contracting supply:</strong> fewer stablecoins than a week ago. Capital has left, for example by redeeming for dollars.</li></ul>"
             "<p>Moving between coins, such as selling Bitcoin for USDT, does not change total supply. Only money entering or leaving changes it.</p>"),
            ("What it can't tell you",
             "<ul><li>Stablecoins are also used for payments and savings, so not all of them are waiting to buy crypto.</li>"
             "<li>Supply growth does not mean the cash will be spent, or spent on a particular coin.</li>"
             "<li>A one-week change is a small window, so it can be noisy.</li></ul>"),
            ("How we show it",
             "<p>The Crypto Playback totals the circulating supply of major dollar-pegged stablecoins across all chains using DefiLlama's data, compares it with seven days ago, and labels the change Expanding or Contracting. The Playback Lab goes deeper with a Stablecoin Flows reading. It describes capital in the market, not what prices will do.</p>"),
        ],
        "faq": [
            ("Is a growing stablecoin supply bullish?", "Not automatically. It means more cash has entered crypto, which can support buying, but there is no guarantee it will be spent or that prices will rise."),
            ("What are the biggest stablecoins?", "USDT (Tether) and USDC (Circle) are the two largest dollar-pegged stablecoins, followed by others such as DAI."),
            ("Does swapping Bitcoin for USDT change stablecoin supply?", "No. Supply changes only when stablecoins are created or redeemed, not when traders swap between coins."),
            ("Where does the stablecoin data come from?", "We use DefiLlama's public stablecoin data, combined across all chains it tracks, and refresh it every 15 minutes."),
        ],
        "related": ["etf-flow.html", "fear-greed-index.html", "macro-risk.html"],
    },
    {
        "slug": "crypto-market-breadth",
        "title": "What Is Crypto Market Breadth? A Plain-English Guide",
        "seo_title": "What Is Crypto Market Breadth? Plain-English Guide",
        "desc": "What crypto market breadth is, why a rally led by a few coins differs from one most coins share in, and how the share of coins above their 50-day average is read.",
        "kicker": "Learn · Market structure",
        "intro": "Market breadth asks how many coins are taking part in a move, not just how far the biggest ones have gone. It helps separate a broad rally from one carried by a handful of large coins.",
        "indicator": ("market-breadth.html", "See the live market breadth reading"),
        "sections": [
            ("Why headlines can mislead",
             "<p>Bitcoin and a few large coins dominate headline numbers. The market can look strong when only a few coins are rising while most others are falling or flat. Breadth looks underneath the headline at how widely the move is shared.</p>"),
            ("How breadth is measured",
             "<p>One common method counts the share of coins trading above their own moving average. If most coins in a group are above their 50-day average, breadth is strong, because most are in short-term uptrends. If only a few are, breadth is weak. The same idea is widely used for stocks, such as the share of S&amp;P 500 companies above their 200-day average.</p>"),
            ("Broad versus narrow",
             "<ul><li><strong>Broad:</strong> most coins are participating. A move like that has more support behind it.</li>"
             "<li><strong>Narrow:</strong> only a few coins are carrying it. A narrow move can be more fragile, because it depends on those few staying strong.</li></ul>"
             "<p>Neither is a forecast. Narrow rallies can last, and broad ones can fade.</p>"),
            ("Limits to keep in mind",
             "<ul><li>It depends on which coins are in the group. Changing the group changes the answer.</li>"
             "<li>A moving-average reading changes slowly, so it will not catch a one-day turn.</li>"
             "<li>It describes the current state of the trend across coins, not what happens next.</li></ul>"),
            ("How we show it",
             "<p>The Crypto Playback tracks a fixed group of 40 major coins by market cap, excluding stablecoins and wrapped or staked tokens. The group is locked in on the first day, so the reading follows the same coins over time. We calculate each coin's 50-day average from stored daily prices and report the share currently above it. Data comes from CoinGecko and is refreshed a few times a day.</p>"),
        ],
        "faq": [
            ("What is a good market breadth reading?", "There is no single good number. A higher share of coins above their average means more coins are trending up together, and a lower share means fewer are."),
            ("Why does breadth matter if Bitcoin is rising?", "Bitcoin can rise while most coins lag. Breadth shows whether the rest of the market is joining in or Bitcoin is moving on its own."),
            ("Which coins does your breadth reading include?", "A fixed universe of 40 major coins by market cap, with stablecoins and wrapped or staked tokens excluded."),
            ("How often is it updated?", "A few times a day. A moving-average reading does not change faster than daily, so it does not need the 15-minute cycle."),
        ],
        "related": ["fear-greed-index.html", "btc-dominance.html", "stablecoin-liquidity.html"],
    },
]

# Which explainer to link from which indicator page (indicator id -> learn slug)
INDICATOR_LEARN = {
    "leverage_heat": "bitcoin-funding-rate",
    "liquidations": "what-is-a-crypto-liquidation",
    "fear_greed": "crypto-fear-and-greed-index",
    "etf_flow": "bitcoin-etf-flows",
    "stablecoin_liquidity": "stablecoin-supply",
    "market_breadth": "crypto-market-breadth",
}

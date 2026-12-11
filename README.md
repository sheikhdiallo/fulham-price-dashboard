# Price justification dashboard (concept)

A student concept for making football ticket prices more transparent, using Fulham's home fixtures as the example.

Every home match is tagged by tier, and each price comes with a breakdown explaining it:

| Tier | Matches |
| --- | --- |
| 🔴 Red | Derbies (Chelsea, Brentford, QPR) and cup knockouts |
| 🟠 Amber | Big 6 clubs and other London derbies |
| 🟢 Green | Standard league games |

You can switch between stands (Riverside, Johnny Haynes, Hammersmith End and Putney End) to see how seat location changes the price, and a fair-price cap limits the most expensive tickets.

> **Unofficial.** This is not affiliated with or endorsed by Fulham FC. Fixtures are real (from [football-data.org](https://www.football-data.org)). Ticket prices, demand figures and stand multipliers are **illustrative**.

## Run it

Open `index.html` in a browser. The fixture data is already included in `data/`.

## Refresh the fixtures

1. Get a free API token from [football-data.org](https://www.football-data.org/client/register).
2. Save it as an environment variable (Command Prompt), then open a new terminal:
   ```
   setx FOOTBALL_DATA_KEY "your-token"
   ```
3. Fetch the latest fixtures:
   ```
   python fetch_fixtures.py
   ```

The script needs Python 3 and no extra packages. It respects the API's rate limit headers. Never commit your token.

## Change the pricing rules

Edit the block marked *Pricing rules* near the top of the script in `index.html`: the base price, the price cap, stand multipliers, and which opponents fall into which tier.

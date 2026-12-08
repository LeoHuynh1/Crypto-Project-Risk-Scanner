# ChainTrust v0.4

An independent, read-only educational prototype for organizing public EVM contract metadata. This project is kept in its own directory and does not replace the repository's existing project.

## Run locally
1. Python 3.10+
2. `python -m venv .venv` and activate it.
3. `pip install -r requirements.txt`
4. Set `ETHERSCAN_API_KEY` as an environment variable using a key obtained directly from Etherscan.
5. `python app.py`
6. Open `http://127.0.0.1:5000`.

Never commit API keys or share them in chat. The key is held server-side and sent only to the explorer API for its request.

## Tests
Run `python -m unittest discover -s tests -v`.

## Implemented
EVM address/network validation; read-only Etherscan API V2 lookup; source verification flag, contract name, compiler and proxy metadata; UTC retrieval timestamp; server-side key handling; health endpoint; unit tests.

Supported chain IDs: Ethereum 1, BNB Smart Chain 56, Base 8453, Sepolia 11155111.

## Limitations
Explorer source verification is not an audit or proof of safety. No owner/admin analysis, holder concentration, liquidity verification, vulnerability detection, scam verdict or investment recommendation.

The live explorer integration has not been independently live-tested in this repository; configure your own API key locally before testing.

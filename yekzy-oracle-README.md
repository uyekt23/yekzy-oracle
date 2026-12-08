# YekTzyOracle — AI Consensus YES/NO Oracle

A GenLayer Intelligent Contract that answers factual YES/NO questions by AI consensus.

## How it works

Anyone can call `ask` with a factual yes/no question. GenLayer validators
independently answer it through `gl.nondet.exec_prompt`, and the answers are
combined with `gl.eq_principle.strict_eq` — so no single LLM response can
settle a question. The consensus answer is stored on-chain and readable by
anyone.

## Methods

- `ask(question: str) -> str` — ask a question, returns `YES` or `NO` (cached on repeat)
- `get_answer(question: str) -> str` — read the stored answer for a question
- `get_question_count() -> u256` — number of questions answered so far

## Deployment (live)

- Network: GenLayer Studio testnet (chain 61999)
- Contract: `0xda8bb65c1f698d9fD983a6a694a895869fd57D3D`
- Deploy tx: `0x3705b172bad7152382ddb90e9969d8e135c175df972e8f978238016e90a4a1eb`
- Explorer: https://explorer-studio-dev.genlayer.com/contracts/0xda8bb65c1f698d9fD983a6a694a895869fd57D3D

Tested live: `ask("Is Jakarta the capital of Indonesia?")` returned `YES`,
verified via `get_answer`. `get_question_count` returned `1`.

## Deploy it yourself

1. Open https://studio.genlayer.com/ and connect a wallet on the Studio network.
2. Create a new contract, paste the full contents of `yekzy_oracle.py`.
3. Run and Debug, then Deploy and wait for FINALIZED.
4. Test with `ask`, then read back with `get_answer`.

## Notes

- Pure Python (`genlayer-py`), no token, no web fetch, no off-chain oracle.
- Intended as a reusable primitive: prediction markets, DAOs and games that
  need a trusted yes/no answer on-chain.

## License

MIT

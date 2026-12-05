---
title: What is a token? Type a sentence and watch it break apart
date: 2026-12-05
subject: llm
audience: builders
kind: explainer
draft: false
summary: A language model never reads your words. It reads tokens: pieces of text from a fixed list, each swapped for a number. Tokens decide what you pay and how much fits in the model's window, and older tokenizers cut Indian languages into far more of them. Pick a sentence below and watch real tokenizer output.
linkedin: "मेरा नाम प्रिया है और मैं पुणे में रहती हूँ।" is 44 characters. One tokenizer cuts it into 43 tokens. A newer one: 14. Same sentence, a third of the price. Pick a sentence and watch it break apart.
deeper: /learn/llm-api-sim/
deeper_label: Simulator: the Claude API
---

Priya's team in Pune built a support assistant that replies in English and Hindi. When the first bill came, the Hindi conversations cost far more than the English ones, though they said the same things.

The model wasn't charging for words. It was charging for tokens. And one simple Hindi sentence, "मेरा नाम प्रिया है और मैं पुणे में रहती हूँ।" (my name is Priya and I live in Pune), is 44 characters that an older tokenizer cuts into 43 tokens. A newer tokenizer cuts the same sentence into 14.

This post shows what a token is, with real output you can play with, and why it matters for your bill.

## Watch a sentence break apart

Pick a sentence, then switch between the two tokenizers.

{{drawing: tok-sim}}

These are real splits from tiktoken, OpenAI's open-source tokenizer library, for two of its encodings: `cl100k_base`, used by the GPT-4 generation, and `o200k_base`, used from GPT-4o on. Here are the counts for all nine sentences.

| Sentence | Characters | cl100k_base | o200k_base |
|---|---|---|---|
| plain English | 23 | 7 | 7 |
| a data engineering sentence | 64 | 16 | 16 |
| a rare word | 54 | 15 | 14 |
| numbers | 44 | 19 | 19 |
| Hindi | 44 | 43 | 14 |
| Hinglish | 51 | 13 | 12 |
| code | 39 | 12 | 12 |
| spaces and capitals | 24 | 6 | 6 |
| emoji | 34 | 9 | 8 |

Other model families, such as Claude, Llama and Gemini, use their own tokenizers, so their counts for the same sentence will differ. The idea is the same everywhere.

## What a token is

{{drawing: tok-cutter}}

A **tokenizer** is the small program that runs before the model. It has a fixed list of text pieces, called its vocabulary: about 100,000 pieces in `cl100k_base` and about 200,000 in `o200k_base`. It cuts your text into pieces from that list, and swaps each piece for its number. A **token** is one of those pieces.

The model never sees letters. "The cat sat on the mat." reaches it as seven numbers: 791, 8415, 7731, 389, 279, 5634 and 13.

The list is learned from a large sample of text. Pieces that show up often become whole tokens; rare ones are built from smaller parts. Play with the examples and you will see the pattern.

- **Common words are one token, usually with their space in front.** " cat", " network", " join".
- **Rare words are cut up.** "Supercalifragilisticexpialidocious" becomes 11 pieces in `cl100k_base`.
- **Numbers are cut into groups.** 1234567.89 becomes "123", "456", "7", ".", "89". The date 2025-03-31 is seven tokens.
- **Capitals change the pieces.** "hello" is one token; "HELLO" is two.
- **Code is cut on its punctuation.** `df.groupBy('city')` is mostly brackets, quotes and dots.

For ordinary English, a rough rule is about four characters per token. Our two plain English examples came out at 3.3 and 4. That rule is what the free-text box in the simulation uses, and it is only a guess.

## Why tokens matter

{{drawing: tok-matter}}

Two things you care about are counted in tokens.

1. **Price.** Model providers charge per token, usually quoted per million tokens, for the tokens you send and the tokens the model writes back. The same message in more tokens costs more.
2. **Room.** Every model has a **context window**: the most text it can consider at once, counted in tokens. Your instructions, the conversation so far, any documents and the answer all share it. More tokens per idea means fewer ideas fit.

There is a third, smaller one: a model writes its answer one token at a time, so an answer that needs more tokens also takes longer to arrive.

## Why Indian languages cost more in older tokenizers

{{drawing: tok-hindi}}

Look at the Hindi sentence in `cl100k_base`. Most of its tokens are not even whole letters. A Devanagari letter takes three bytes in the standard text encoding computers use. When the vocabulary has no piece for a letter, the tokenizer falls back to bytes, and one letter often becomes two tokens. Those are the dashed "byte" tags in the simulation.

A vocabulary built from a text sample with little Hindi has few Hindi pieces in it. `o200k_base` has twice the room, and it holds whole Hindi words such as " नाम" (name) and " में" (in). The same sentence drops from 43 tokens to 14.

Two more things the examples show:

- **Hinglish is cheap.** "Kal ka dashboard galat tha, revenue double ho gaya." is Hindi in Latin letters, and it costs 13 or 12 tokens, about the same as English.
- **Emoji can cost two tokens each.** ✅ was two byte pieces in `cl100k_base` and one token in `o200k_base`. 😬 was two in both.

If you build for Indian users, count tokens on real messages in each language you support, with the tokenizer of the model you actually use.

## What goes wrong

1. **Budgeting in words.** A word is anything from one token to eleven. Budget in tokens, measured on your own text.
2. **Using one tokenizer's count for another model.** Our numbers are for two OpenAI encodings. Claude, Llama and Gemini cut text differently. Use the token counter your provider publishes.
3. **Trusting four characters per token everywhere.** It roughly holds for English. For Hindi in `cl100k_base` it was closer to one character per token.
4. **Forgetting the answer.** The tokens the model writes back are billed too, and a long answer can cost more than the question.
5. **Testing only in English.** If half your users write in Tamil or Hindi, half your bill is in a language you never measured.

## Five questions to check your own token budget

1. Which tokenizer does your model use, and have you counted tokens with it?
2. How many tokens does a typical conversation use, question and answer together?
3. Have you measured each language your users write in?
4. How close does your longest conversation get to the context window?
5. Do your dashboards show cost per conversation in tokens, or only the monthly total?

Words are how you write; tokens are how you pay.

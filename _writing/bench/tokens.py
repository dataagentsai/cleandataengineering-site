"""Post: What is a token? Real tokenizer output for example sentences, from OpenAI's open-source tiktoken library.

Two encodings: cl100k_base (GPT-4 era) and o200k_base (GPT-4o era). Other model families (Claude, Llama, Gemini) use their
own tokenizers, so their counts differ; the idea is the same. Writes tokens.json with every piece and its id.
"""
import json
from pathlib import Path

import tiktoken

SENTENCES = [
    ("plain English", "The cat sat on the mat."),
    ("a data engineering sentence", "Spark shuffles 1 GB across the network during a sort-merge join."),
    ("a rare word", "Supercalifragilisticexpialidocious pipelines are rare."),
    ("numbers", "Revenue was 1234567.89 rupees on 2025-03-31."),
    ("Hindi", "मेरा नाम प्रिया है और मैं पुणे में रहती हूँ।"),
    ("Hinglish", "Kal ka dashboard galat tha, revenue double ho gaya."),
    ("code", "df.groupBy('city').agg(F.sum('amount'))"),
    ("spaces and capitals", "HELLO hello Hello  hello"),
    ("emoji", "Pipeline green ✅ but table empty 😬"),
]


def main():
    out = {"library": f"tiktoken {tiktoken.__version__}", "encodings": {}}
    for enc_name in ("cl100k_base", "o200k_base"):
        enc = tiktoken.get_encoding(enc_name)
        rows = []
        for label, s in SENTENCES:
            ids = enc.encode(s)
            pieces = [enc.decode_single_token_bytes(i).decode("utf-8", errors="replace") for i in ids]
            rows.append({"label": label, "text": s, "chars": len(s), "words": len(s.split()), "tokens": len(ids), "ids": ids, "pieces": pieces})
        out["encodings"][enc_name] = {"vocab_size": enc.n_vocab, "sentences": rows}
        print(enc_name, [(r["label"], r["tokens"]) for r in rows])
    Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

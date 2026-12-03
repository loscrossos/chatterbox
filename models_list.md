# Chatterbox Offline Model Weights

This fork (`loscrossos/chatterbox`) enforces strictly offline model loading from local `checkpoints/` directories (or `CHATTERBOX_MODELS_DIR`). All `snapshot_download` and `hf_hub_download` network calls have been replaced with strict local disk resolution.

- **License (Code & Weights):** MIT License (commercial use permitted)

## 1. Chatterbox-Turbo (Default — English + Native Paralinguistic Tags)

- **Hugging Face Repo:** `https://huggingface.co/ResembleAI/chatterbox-turbo` (not gated)
- **Local Directory:** `checkpoints/chatterbox-turbo/`
- **Total Size:** ~2.99 GB (~4–6 GB VRAM)

| File | Size | Direct Resolve URL |
|---|---|---|
| `added_tokens.json` | 418 B | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/added_tokens.json` |
| `merges.txt` | 456.3 KB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/merges.txt` |
| `special_tokens_map.json` | 470 B | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/special_tokens_map.json` |
| `t3_turbo_v1.yaml` | 8.5 KB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/t3_turbo_v1.yaml` |
| `tokenizer_config.json` | 3.9 KB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/tokenizer_config.json` |
| `vocab.json` | 999.2 KB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/vocab.json` |
| `conds.pt` | 169.5 KB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/conds.pt` |
| `ve.safetensors` | 5.7 MB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/ve.safetensors` |
| `s3gen_meanflow.safetensors` | 1.06 GB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/s3gen_meanflow.safetensors` |
| `t3_turbo_v1.safetensors` | 1.92 GB | `https://huggingface.co/ResembleAI/chatterbox-turbo/resolve/main/t3_turbo_v1.safetensors` |

## 2. Chatterbox-Multilingual (Optional — 23 Languages + Emotion Exaggeration)

- **Hugging Face Repo:** `https://huggingface.co/ResembleAI/chatterbox` (not gated)
- **Local Directory:** `checkpoints/chatterbox-multilingual/`
- **Total Size:** ~3.21 GB (~4–6 GB VRAM)

| File | Size | Direct Resolve URL |
|---|---|---|
| `grapheme_mtl_merged_expanded_v1.json` | 70.0 KB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/grapheme_mtl_merged_expanded_v1.json` |
| `Cangjie5_TC.json` | 1.92 MB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/Cangjie5_TC.json` |
| `conds.pt` | 107.4 KB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/conds.pt` |
| `ve.pt` | 5.7 MB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/ve.pt` |
| `s3gen.pt` | 1.06 GB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/s3gen.pt` |
| `t3_mtl23ls_v2.safetensors` | 2.14 GB | `https://huggingface.co/ResembleAI/chatterbox/resolve/main/t3_mtl23ls_v2.safetensors` |

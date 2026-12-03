DRAFT FOR SRUJAN. NOT SENT.
We built the new working setup for Vault Vision as a small core with tests, and our OCR work sits on top of it as a separate layer.
We checked the licences of the base models from their own pages: Qwen3.5 and Paddle's models are free for us to sell; Qwen3-VL is Apache-2.0 per its model card and we will confirm the licence file before selling; and Bodhan is not, because hosting it needs approval and shared versions must keep its licence.
We took Bodhan out of the product's default path, so the product now uses the other readers.
We have no new OCR score today, because we have not run any model on our test set yet.
Next we test two or three open bases, including one that is not Chinese, on our frozen page set.
From you we need the disk space on the GPU box (about 100 GB) and the labelling people, as we discussed.

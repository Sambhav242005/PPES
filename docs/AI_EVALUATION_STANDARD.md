# AI evaluation and research standard

Since many of your projects involve AI research, LLMs and neural architectures, traditional software testing is insufficient.

We need a separate evaluation standard.

| Evaluation category | Metrics                                      |
| ------------------- | -------------------------------------------- |
| Model quality       | Accuracy, F1, perplexity, task success       |
| Retrieval           | Recall\@K, precision\@K, MRR, nDCG           |
| Inference latency   | TTFT, TPOT, p50, p95, p99                    |
| Throughput          | Tokens/sec, requests/sec                     |
| Memory              | Peak RAM, peak VRAM, KV cache size           |
| Context efficiency  | Input tokens per completed task              |
| Agent quality       | Verified task success rate                   |
| Agent efficiency    | Tokens and tool calls per successful task    |
| Reliability         | Error rate, retries, recovery rate           |
| Hallucinations      | Unsupported claim rate                       |
| Tool usage          | Correct tool selection and execution         |
| Safety              | Unauthorized operation attempts and outcomes |

## **Research experiment requirements**

Each experiment must record the model, dataset, baseline, hardware, software configuration, random seed where applicable, evaluation methodology, raw results and limitations.

For your local model experiments, the hardware constraint of an RTX 4070 Ti with 12GB VRAM should be an explicit part of the experiment configuration when that is the intended deployment target.

We must also prevent evaluation leakage, benchmark cherry-picking and comparisons between materially different computational budgets without disclosure.

## **12. Research and AI model development standard**

Your research projects need additional requirements beyond ordinary application development.

| Requirement       | Standard                                            |
| ----------------- | --------------------------------------------------- |
| Research question | Clearly define what is being investigated           |
| Hypothesis        | State the expected technical improvement            |
| Baseline          | Compare against an existing approach                |
| Fair comparison   | Control relevant parameters and compute budgets     |
| Ablation studies  | Evaluate the contribution of each component         |
| Reproducibility   | Record seeds, hardware, datasets and configurations |
| Evaluation        | Use measurable accuracy and performance metrics     |
| Resource analysis | Report RAM, VRAM, throughput and latency            |
| Failure analysis  | Explain where and why the method fails              |
| Conclusions       | Make claims only as strong as the evidence          |

For example, if we develop a new KV-cache compression method, we should not just measure the reduction in VRAM. We must also evaluate perplexity, long-context retrieval, inference speed, generation quality and the computational overhead of compression.

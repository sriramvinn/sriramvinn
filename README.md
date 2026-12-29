<p><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/hero-phone-still.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hero-still.svg">
  <img src="./assets/hero.svg" width="100%" alt="Sriram Vinnakota. I build AI agents that know when to ask a person. A gold mirror cube is solved in four turns while an illustrated confidence value climbs past 0.90, where the agent stops asking and acts.">
</picture></p>

AI engineer with nearly four years building agents, search and other LLM products in Python and TypeScript. Lead AI Engineer at ToggleNow until September 2026, leading 8 engineers across three AI products. **At a global company with 40+ SAP systems, support mail fell by 70% with the agent system I designed.** Now co-founder and Director of Technology at Bridge91. MSc in Artificial Intelligence, Queen Mary University of London.

**[Talk to me on LinkedIn](https://www.linkedin.com/in/sriramvinnakota)** · [Work](https://github.com/sriramvinn/sriramvinn#the-same-question-at-work) · [Skills](https://github.com/sriramvinn/sriramvinn#skills)

## The question I work on

When should an agent act, and when should it stop and ask?

Say a mistake costs $c_{\text{err}}$ and asking a person costs $c_{\text{ask}}$. If the agent is right with probability $p$, acting is cheaper than asking only when

```math
(1-p)\,c_{\text{err}} < c_{\text{ask}} \quad\Longleftrightarrow\quad p > 1-\frac{c_{\text{ask}}}{c_{\text{err}}}
```

If a mistake costs ten times as much as asking a person, the agent should act above 0.90 and ask below it. C. K. Chow derived this [reject rule in 1970](https://doi.org/10.1109/TIT.1970.1054406).

The hard part is $p$. [Modern neural networks are often overconfident](https://arxiv.org/abs/1706.04599), so the same rule can fail with the right threshold. I simulated 200,000 tasks to see how badly.

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/rule-phone.svg">
  <img src="./assets/rule.svg" width="100%" alt="Cost per task against the confidence threshold. At 0.90 an overconfident agent costs 0.99 per task, nearly the 1.00 of always asking. After temperature scaling it costs 0.75.">
</picture></p>

Too sure of itself, the agent costs 0.99 a task. Asking a person every single time costs 1.00. Dividing its log-odds by one number, fitted on 1,000 labelled tasks, brings the cost down to 0.75, about the same as an agent that knows its own odds exactly.

I made this agent overconfident by multiplying its log-odds by 2.5, so one number can undo it. Real models are messier. An LLM agent does not hand you a ready $p$ either. You build one, from token probabilities, from asking several times and comparing, or from two methods agreeing, and then check it against labelled cases. The [search test below](https://github.com/sriramvinn/sriramvinn#search-at-ansearch) tries the last one. Code: [`lab/ask.py`](./lab/ask.py)

## The same question at work

The formula is my way of explaining the choice. The simulated, send-limit and SciFact charts are my own experiments, separate from the products below.

### Digybots, at ToggleNow

**Support mail fell by 70% and raising a request went from days to minutes**, at a global company with 40+ SAP systems. I designed this multi-agent system, led the team and wrote code. Python, LangGraph, LangSmith.

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/digybots-phone.svg">
  <img src="./assets/digybots.svg" width="100%" alt="Architecture of Digybots. An employee asks for new access, a password reset or help with an SU53 error. Digybots, built with LangGraph and Python, searches the customer's SAP systems for roles and for what colleagues have, recommends a role and raises the request. An approver approves it or changes the role. When the role does not exist yet, a support person takes over. LangSmith traces find the step that went wrong, and automatic evals are updated for each customer.">
</picture></p>

Digybots can search, recommend and raise. Only a person can approve. Digybots also hands over when the role does not exist yet, or when the facts are not in the system. Diagram: [draw.io file](./assets/digybots.drawio)

### A bank-matching tool, at Bridge91

**I caught a false score.** An early run looked 82.9% right, but the tool could see fewer than half of the 417 accounts it had to choose from. With the full list the score fell to 62.3%. Each square below is one answer.

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/score-phone.svg">
  <img src="./assets/score.svg" width="100%" alt="Two runs, one square per answer. Run one: 34 of 41 right, 82.9%, with 191 of 417 accounts in view. Run two: 38 of 61 right, 62.3%, with all 417 in view. 20 more answers brought 4 more right and 16 more wrong.">
</picture></p>

The two percentages hide the decision. In total, 20 more answers brought 4 more right ones and 16 more wrong ones. By the rule above, that trade is worth it only if a mistake costs less than $20/16 = 1.25$ times asking a person. A longer list of options is not enough. The tool also has to know when to leave a line for a person. It is not live yet.

<details>
<summary>The intervals, the final run and what changed</summary>

<br>

| Run | Right / answered | Score | 95% interval (Wilson) |
|---|---|---|---|
| 191 of 417 accounts in view | 34 / 41 | 82.9% | 68.7% to 91.5% |
| All 417 in view | 38 / 61 | 62.3% | 49.7% to 73.4% |
| Final run | 32 / 43 | 74.4% | 59.8% to 85.1% |

With this few lines the intervals are wide, so I would not lean on the scores alone. The final run had fixed rules first: they matched 50 lines, and all 48 that could be checked were right. The model then answered 57 of its 99 lines. 32 matched the books and 11 didn't. 13 needed accounts created later and 1 could not be compared, so those 14 are left out of the score. The 13 had no right account yet, so the tool should have asked. Count them as mistakes and the final run is 32 of 56, or 57.1%.

The build now stops if an account used in past entries is missing. A person approves every line. Code for the intervals: [`lab/score.py`](./lab/score.py)

</details>

### Email tools for agents, at Bridge91

**No prompt can get round the Gmail sending limits, because they are in the code.** I built two MCP servers that let agents use Gmail and Zoho Mail. One test asks for 20 sends at once with a limit of 5, and exactly 5 are allowed.

It is easy to get wrong. If the code checks the count and then sends, twenty calls can all read "0 sent" before any of them writes.

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/limit-phone.svg">
  <img src="./assets/limit.svg" width="100%" alt="Twenty sends at once with a limit of five. Checking and then sending allows all 20. Checking and counting in one atomic step allows exactly 5.">
</picture></p>

```sql
UPDATE quota SET used = used + 1
WHERE used < 5;
-- one row changed: send
-- no row changed: refuse
```

The chart and the SQL come from a small rebuild you can run, 30 trials each way: [`lab/limit.py`](./lab/limit.py). The real tool handles sends one at a time and takes the slot before it sends. If the send then fails, the slot stays used, so a failure can only make it send fewer.

### Search, at Ansearch

**The search I built became the main way people searched the live product.** It used hybrid search, HyDE and RAGFusion on MongoDB Atlas, with every call traced in Langfuse.

I can't share that code, so here is the core idea on a public benchmark: [SciFact](https://arxiv.org/abs/2004.14974), with 300 test claims and 5,183 abstracts. BM25 matches words, embeddings match meaning, and reciprocal rank fusion scores each abstract by its place in both lists:

```math
\text{score}(d) = \sum_{r \in \{\text{BM25},\ \text{embeddings}\}} \frac{1}{60 + \text{rank}_r(d)}
```

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/search-phone.svg">
  <img src="./assets/search.svg" width="100%" alt="nDCG at 10: BM25 0.659, embeddings 0.720, fused 0.711. The first result is right 89% of the time when both methods pick the same one, over 149 claims, and 32% when they differ, over 151 claims.">
</picture></p>

Fusion didn't win here. On nDCG@10, where 1 is a perfect ranking, embeddings alone scored 0.720, the two fused 0.711 and BM25 0.659. The useful part is agreement. On 149 of the 300 claims both methods put the same abstract first, and it was right 89% of the time. When they differed, the fused first answer was right 32% of the time. A wide score gap inside the embedding search alone does nearly as well, 87% on the same number of claims. Both signals have a limit: at 89%, acting pays only if a mistake costs less than about nine times asking a person. Code: [`lab/search.py`](./lab/search.py)


### And also

- **FF Trust, at ToggleNow. From idea to production in three months.** I led and built it. It checks SAP emergency-access logs and leaves people less than a third of what they used to review. TypeScript, React, Express, PostgreSQL.
- **Two client portals, for UpStart91. One went live 17 days after its first commit.** UpStart91 is a tax and filings firm, and I do this outside my jobs. I am the only engineer on both: [tax.upstart91.com](https://tax.upstart91.com) and [portal.filings91.com](https://portal.filings91.com), the 17-day one.

## Code you can read

Most of my work belongs to the companies above. Start with these.

- **[The lab](./lab)** has the four small experiments on this page. Each is one short file you can run, and the four charts show their output.
- **[Resume coach](https://github.com/sriramvinn/resume_optimiser_agent)** rewrites a CV for one job. A second model call checks the draft for invented facts, and a failed draft is rewritten up to twice. LangGraph, Gemini, Streamlit.
- **[DINO fine-tuning](https://github.com/sriramvinn/OpenCV-DINO-Fine-Tuning)** tunes a pre-trained detector to find people, on 160 images. Average precision went from 0.494 to 0.546 on 40 validation images, which were also used to pick the checkpoint.

## Skills

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/skills-phone.svg">
  <img src="./assets/skills.svg" width="100%" alt="Agents: LangGraph at ToggleNow, MCP servers at Bridge91, tool calling, long-term memory, human approval steps. Search: hybrid search, RAG and embeddings at Ansearch, BM25, HyDE, reranking. Testing: evals and LangSmith at ToggleNow, Langfuse at Ansearch. Models: Claude, Gemini, Azure OpenAI, Bedrock. Training: PyTorch, DeepSpeed, fine-tuning. Back end: Python, TypeScript, FastAPI, Node.js, Hono, Express. Front end: React, Vue 3. Data: PostgreSQL, PgVector, Pinecone, MongoDB Atlas, SQL. Cloud: AWS, Azure, GCP, Docker, CI/CD.">
</picture></p>

<details>
<summary>About the cube</summary>

<br>

It is a mirror cube. Every side is the same colour and the outer layers all have different thicknesses, so you solve it by shape. It still turns like a normal 3x3, so it has the same 43,252,003,274,489,856,000 positions, and [none is more than 20 moves from solved](https://doi.org/10.1137/140973499). The one at the top is four turns away: D' F R' U.

I solve these for fun, along with the 3x3, 4x4, 5x5 and Mastermorphix.

Icons in the diagram: [Phosphor](https://github.com/phosphor-icons/core) (MIT) and [Simple Icons](https://github.com/simple-icons/simple-icons) (CC0).

</details>

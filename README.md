<p><picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/hero-phone-still.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-phone.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hero-still.svg">
  <img src="./assets/hero.svg" width="100%" alt="Sriram Vinnakota. I build AI agents that know when to ask a person. A gold mirror cube turns until it is solved.">
</picture></p>

AI engineer with nearly four years building agents, search and other LLM products in Python and TypeScript. Lead AI Engineer at ToggleNow until September 2026, leading 8 engineers across three AI products. Now co-founder and Director of Technology at Bridge91. MSc in Artificial Intelligence, Queen Mary University of London.

**[Talk to me on LinkedIn](https://www.linkedin.com/in/sriramvinnakota)**

## Work

**Digybots, at ToggleNow. Support mail fell by 70% at a global company.** At that company, with 40+ SAP systems, raising a request went from days to minutes. I designed this multi-agent system, led the team and wrote code. It recommends the SAP role a person needs and raises the request. A person approves every request, and takes over when the role doesn't exist yet or the information isn't in the system. I built automatic evals and updated them for each customer. Python, LangGraph, LangSmith.

**FF Trust, at ToggleNow. From idea to production in three months.** I led and built it. It checks SAP emergency-access logs and leaves people less than a third of what they used to review. TypeScript, React, Express, PostgreSQL.

**Search, at Ansearch. It became the main way people searched.** I built the retrieval behind the live product: hybrid search, HyDE and RAGFusion on MongoDB Atlas, with every call traced in Langfuse.

**Email tools for agents, at Bridge91. No prompt can get round the Gmail sending limits.** Two MCP servers let agents use Gmail and Zoho Mail. The Gmail limits are in the code. One test asks for 20 sends at once with a limit of 5, and exactly 5 are allowed.

**Two client portals, for UpStart91. One went live 17 days after its first commit.** UpStart91 is a tax and filings firm, and I do this outside my jobs. I am the only engineer on both: [tax.upstart91.com](https://tax.upstart91.com) and [portal.filings91.com](https://portal.filings91.com), the 17-day one.

## How I test

**I caught a false score.** I built a tool that matches bank lines to the right accounts. An early run looked 82.9% right, but more than half of the accounts were missing from its list.

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/scores-phone.svg">
  <img src="./assets/scores.svg" width="100%" alt="The same tool, scored twice. First score: 82.9% right on the lines it answered, when it could see only 191 of the 417 accounts. Second score: 62.3% right on the lines it answered, when it could see all 417 accounts.">
</picture></p>

With the full list it answered 20 more lines, and more of its answers were wrong. The build now stops if an account used in past entries is missing.

In the final run, fixed rules matched 50 lines, and all 48 that could be checked were right. The model answered 57 of its 99 lines: 32 matched the books, 11 didn't, 13 needed accounts created later, and 1 could not be compared. A person approves every line. The tool is not live yet.

## Code you can read

Most of my work belongs to the companies above. Start with these two.

- **[Resume coach](https://github.com/sriramvinn/resume_optimiser_agent)** rewrites a CV for one job. A second model call checks the draft for invented facts, and a failed draft is rewritten up to twice. LangGraph, Gemini, Streamlit.
- **[DINO fine-tuning](https://github.com/sriramvinn/OpenCV-DINO-Fine-Tuning)** tunes a pre-trained detector to find people, on 160 images. Average precision went from 0.494 to 0.546 on 40 validation images, which were also used to pick the checkpoint.

## Skills

<p><picture>
  <source media="(max-width: 600px)" srcset="./assets/skills-phone.svg">
  <img src="./assets/skills.svg" width="100%" alt="Agents: LangGraph at ToggleNow, MCP servers at Bridge91, tool calling, long-term memory, human approval steps. Search: hybrid search, RAG and embeddings at Ansearch, BM25, HyDE, reranking. Testing: evals and LangSmith at ToggleNow, Langfuse at Ansearch. Models: Claude, Gemini, Azure OpenAI, Bedrock. Training: PyTorch, DeepSpeed, fine-tuning. Back end: Python, TypeScript, FastAPI, Node.js, Hono, Express. Front end: React, Vue 3. Data: PostgreSQL, PgVector, Pinecone, MongoDB Atlas, SQL. Cloud: AWS, Azure, GCP, Docker, CI/CD.">
</picture></p>

The gold cube is a mirror cube. Every side is the same colour, so you solve it by shape. I solve those for fun, along with the 3x3, 4x4, 5x5 and Mastermorphix.

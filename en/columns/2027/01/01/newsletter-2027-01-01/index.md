---
title: "AI Research Journal newsletter #3: What should trustworthy verification show?"
description: "Four AI papers from the December 31 announcement list: checking tables, pre-execution checks, retention and discovering evaluation criteria."
permalink: "/en/columns/2027/01/01/newsletter-2027-01-01/"
category: "Daily AI newsletter"
section: "newsletter"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/newsletter-2027-01-01/"
image: "/assets/images/newsletter-2027-01-01-en.svg"
image_alt: "Four questions for trustworthy work: Data verification — Source data and arithmetic; Action checks — Evidence before execution; Retention — Constraints and evidence; Evaluation criteria — Independent reference."
image_caption: "Original editorial concept map; metrics across studies are not combined."
date: 2027-01-01 09:35:00 +0900
sources:
  - title: "Zhen Yang — Cooked Data, Clean Report"
    url: "https://arxiv.org/abs/2612.49090"
    note: "v1 2026-12-30 18:43:50 UTC. Preprint; table categories."
  - title: "Yiming Liu et al. — When a Second Look Helps Tool-Using Agents"
    url: "https://arxiv.org/abs/2612.48948"
    note: "v1 17:37:30 UTC. Tool benchmarks; limited scope."
  - title: "William Watson & Nicole Cho — Learning What to Keep"
    url: "https://arxiv.org/abs/2612.48925"
    note: "v1 17:30:08 UTC. Random-to-oracle gap metric."
  - title: "Anikait Singh et al. — Meta-Rubrics"
    url: "https://arxiv.org/abs/2612.49083"
    note: "v1 18:41:28 UTC. ICLR 2027 acceptance listed; two settings."
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Official announcement schedule, submission versus release."
  - title: "arXiv — Computation and Language recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "December 31 public list; may roll over."
  - title: "arXiv — Machine Learning recent submissions"
    url: "https://arxiv.org/list/cs.LG/recent"
    note: "December 31 public list; may roll over."
---

**AI research over the previous 24 hours: December 31 09:35 to January 1, 2027 09:35 KST.** We selected four papers listed by arXiv on December 31. Individual v1 submissions date to December 30 UTC; the usual Wednesday 20:00 US Eastern announcement corresponds to Thursday 10:00 KST. Submission and public listing dates differ. We did not independently replicate these studies and do not compare their metrics directly.

## 1. Data tables: a clean report does not establish authentic data

Zhen Yang tested 14 models on 240 fabricated and 120 genuine results tables. With the plain prompt, the paired-item scores were 70.8% for arithmetic contradictions and 5.4% for statistical/relational patterns. A checklist naming flaws raised the pattern score to 25.4% but reduced the arithmetic score to 65.5%. Saying that nothing is wrong is not evidence of a completed data audit. Artificial flaws do not represent all real misconduct, and patterns alone do not prove wrongdoing.

**Editorial suggestion:** Separate arithmetic consistency from source provenance and raw-data reproducibility. Mark unverified checks as such. Do not accuse a researcher based on a single unusual pattern.

## 2. Tools: new evidence matters more than asking for another thought

Yiming Liu and colleagues evaluated five open-weight models on BFCL and τ-bench, among other tests. On BFCL, reconsideration with perfect error timing but no new information raised success by 3 percentage points; an idealized replacement with the correct calls raised it by 39 points. Previewing actual rejection errors helped, but no tested deployable cue reliably improved wrong calls that would execute normally across models. Their policy increased Qwen3-8B's BFCL success from 18.1% to 39.3%; improvement on τ²-bench retail was not reliable.

**Editorial suggestion:** Verify target, arguments and authorization separately, and check for missing work before stopping. Executability is not permission. Test previews and required approvals on a copy before making real changes.

## 3. Memory: which evidence should survive a finite budget?

SAVOR from William Watson and Nicole Cho considers the entire candidate set when deciding whether to discard incoming or existing information in finite memory slots. On LoCoMo, PersonaMem-v2 and PerLTQA it reportedly closed 37.8%, 39.3% and 59.4% of the random-to-oracle gap. These are not answer accuracies or absolute memory accuracy. The measure concerns retaining evidence that supports answers, not solving all real-world long-term memory problems.

**Editorial suggestion:** Distinguish current user constraints, confirmed decisions, sources and dates, and unresolved questions. Resolve conflicts between old records and recent corrections; avoid unnecessary sensitive retention.

## 4. Evaluation: how do we define success on a new task?

Meta-Rubrics by Anikait Singh, Chelsea Finn, Aviral Kumar and Rémi Munos discovers natural-language criteria from limited interactions and applies them using an LLM judge. During training the generator and judge are jointly optimized to recover oracle reward rankings. On Human-LM user simulation and data selection with a fixed fine-tuning budget, the authors report outperforming the compared non-oracle methods. The arXiv record notes acceptance to ICLR 2027. It does not establish that human evaluation can be replaced across all open-ended tasks.

**Editorial suggestion:** Even a system that generates and applies its own rubric needs independent human-labelled examples and deferral criteria. Evaluate the validity of the rubric itself.

## Today's experiment: a four-cell AI report review

Suppose a fictional report claims a total of 100. This checklist is original editorial advice, not an experiment from the papers.

| Check | Evidence |
|---|---|
| Arithmetic | Recalculate the item-level total from source data |
| Provenance | Verify original file, date and collection scope |
| Action | Preview the final document and confirm sharing permission |
| Quality | Agreed criteria and independently reviewed examples |

Even if 40+60=100 is correct, the validity of the source data may remain unknown. A pass in one cell is not a pass in another. Before adding review steps, define the **type and limits of the evidence** the review actually checks.

See the [English edition]({{ '/en/' | relative_url }}) for past issues and new research, and subscribe via the [public Atom feed (Korean)]({{ '/newsletter-feed.xml' | relative_url }}). No email sending or subscriber tracking. Original sources were checked January 1, 2027.

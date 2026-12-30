# AI 연구 노트 / AI Research Journal

Git-backed Korean AI editorial journal. Initial host: GitHub Pages, non-commercial editorial mode. No external scripts, no cookies or fake revenue identifiers. General monetization and automatic ad serving remain disabled; the authorized proof article and homepage carry one explicitly disclosed affiliate banner for the site registration review.

## Deployment
1. Create a dedicated public repository `julelight94/ai-research-journal` (or another explicitly chosen new repository).
2. Commit files from this directory into main at the repository root, without a .nojekyll marker.
3. In GitHub repository Settings → Pages, choose Deploy from a branch → main → /(root) and Save.
4. The expected project site is `https://julelight94.github.io/ai-research-journal/`. Wait for deployment, verify the actual page and RSS using the browser. If using a different host or repo, update the `url` and `baseurl` fields of `_config.yml`; do not overwrite a separate site.
5. Jekyll's supported feed and sitemap plugins generate the RSS/Atom feed and sitemap. New commits trigger the standard Pages build.

## Scheduled publication (exact contract)
On each scheduled one-hour wake: first get repo metadata/read the latest posts, look for new verified source material and avoid duplicates. A meaningful researched daily column is preferred. Do not publish empty, repeated, fabricated or SEO-filler columns for the sake of the hourly clock. If a genuinely ready article exists, create one file for each new column in `_posts/YYYY-MM-DD-unique-lowercase-slug.md` using the GitHub connector's create_file method on main. Always check the path doesn't exist beforehand. Each file starts with the front matter in the exact sample below, followed by plain Markdown paragraphs and headings. Dates in Korea timezone must be at or before actual publication time. The live path is `/columns/YYYY/MM/DD/unique-lowercase-slug/`. No additional index, sitemap or RSS edits are needed, they rebuild automatically. Read the published page and/or deployment state to verify.
```yaml
---
title: "칼럼 제목"
description: "독립적인 1~2문장 요약"
date: YYYY-MM-DD HH:MM:SS +0900
category: "연구 해설"
section: ai
tags:
  - AI 에이전트
image: "/assets/images/your-original-diagram.svg"
image_alt: "그림이 전달하는 핵심 정보"
image_caption: "편집부 제작 도표 · 사실 자료 출처 또는 예시 표기"
mid_article_ads: true
sources:
  - title: "저자 — 자료 제목"
    url: "https://official.example"
    note: "자료 유형, 발표 날짜 및 제한점"
---
```
For visuals, add original, licensed or public-domain assets with attribution as appropriate, never copy another publication's illustrations without permission. Prefer self-contained factual SVGs or authorized generated images in assets/images/ with concise descriptive alt text and a useful caption. The page layout automatically displays each article's image and homepage thumbnail. Add exactly one or more meaningful body boundaries using `{% include mid-ad.html %}` only as needed; while ads are disabled this renders nothing and reserves no empty space. Game posts use the same path and Markdown contract with `section: game`, an explicit `game: "WoW Classic Forever"` (or verified game name), and `category: "게임 동향"` or `category: "게임 가이드"`. They appear in the Game section, archive, feed and sitemap. Do not repeat/extract other creators’ articles or video transcripts; use official facts and independently written analysis. Keep uncertain community claims labelled as unconfirmed.

Everyday consumer posts use the same path and content contract with `section: life` and `life_topic` exactly one of `생활비 절약`, `가전·IT`, `집안일·살림`, `여행·여가`, `생활 속 AI`. Set a descriptive category, verify time-sensitive prices/rules on official sources, distinguish sample calculations from actual prices/tariffs, and cite meaningful evidence. They render in the dedicated `/life/` section, homepage's life block (not the AI block), archive, feed, and sitemap. Never add live ad code, affiliate links, unverified bestseller claims, or private data without authorized approval.

Newsletter posts use `section: newsletter`, `category: "오늘의 뉴스레터"` (or another truthful digest label), a descriptive title and an original/publicly authorized visual. The public `/newsletter/` list and newsletter-only Atom feed `/newsletter-feed.xml` derive automatically from these posts. Keep digests AI-focused (research, AI industry, technical advances, practical AI applications; exclude unrelated game and lifestyle coverage), original, summarize only articles publicly published and link them by relative_url, include source links, no private data or unrelated revenue figures. Subscribers use RSS only; do not create email lists, send email, store subscriber identities or install tracking without separate authorization. Newsletter posts are intentionally excluded from the main AI section, while retained in the all-post archive/feed/sitemap.

Never include access keys, private chats or user data. Clearly label editorial Q&A as constructed discussion, not real researcher correspondence. Do not fabricate quotes or measurements. Use sources only after verification. No affiliate link can be displayed without authorization and verification.

## AI search discoverability and citation quality
Keep all published articles public and crawlable by search engines (the dedicated domain root robots.txt allows all public URLs and lists the project sitemap; OAI-SearchBot and Bingbot are included by the wildcard). The BlogPosting JSON-LD mirrors visible titles, authors, publication/actual modification dates, source links and images; do not invent persons, ratings, hidden FAQs, measurements or publication updates. Keep stable canonical URLs, semantic headings, accessible captions, independently checked citations and useful related article links. Prefer a concise answer in the summary, exact units/dates/regions and genuinely original examples, reproducible data or verified comparisons; explicitly label untested recommendations and assumptions. Do not create keyword variants, fake reviews, link schemes, prompt-injection text or special markup purporting to force AI citations. Google does not require special AI-only files. Reference official guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide ; https://developers.openai.com/api/docs/bots ; https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c . Indexing, retrieval and citation are not guaranteed.
 
## Monetization
`_data/monetization.yml` stores off-by-default public-only config. Keep both disabled on GitHub Pages unless host commercial policy is confirmed; migrate to a commercial-friendly static host and own/approved domain for AdSense if required. Never store secrets. Coupon/affiliate links must be actual approved account-generated links, with adjacent mandated disclosure and sponsored rel attribute. The operator clarified that the previously supplied link was a personal Coupang Rewards referral, not a Coupang Partners cash-affiliate link. It has been removed from the source entirely and must not be advertised as Partners or counted as cash revenue. The distinct disabled `personal_rewards` config is deliberately unused by templates and contains no links. For the explicitly authorized review proof only, the supplied Partners URL may be displayed on the single matching post with `affiliate: true` and `affiliate_key: g304-registration-proof`, when `coupang.review_proof_enabled` is true; general `coupang.enabled` remains false. The exact operator-provided official iframe is displayed once on that article and once on the homepage, guarded by `banner_enabled` and `homepage_banner_enabled`. The iframe uses the supplied source, dimensions and referrer policy; its external load is disclosed in the privacy statement. Never click the banner or affiliate URL for testing. This is for site registration review and does not assert approval. Do not add affiliates to other posts or activate broader placement until site approval and commercial-use hosting eligibility are verified. The privacy statement describes the proof link. Verify visible disclosure/rels from markup without opening or clicking tracking URLs. Do not claim bestseller status, price, benefits or conversion rates absent verified evidence. The ad client metadata hook is present; no Google ad script runs. Following actual account/site approval and any applicable CMP/privacy consent requirements, insert the official account's code into the template in a policy-compliant way and publish the account-generated ads.txt at the approved domain root. Update the privacy statement only to match the actual implementation. For future authorized mid-article serving, `adsense.mid_article.enabled`, `adsense.mid_article.approved`, `adsense.enabled` and valid slot/client identifiers must all be confirmed; the guarded markup is prepared but no ad loader or serving activation has been installed. Only after the actual approved site and required consent configuration are verified may an official provider implementation be added. Never click test/live ads yourself.

## Local preview
Install Ruby/Jekyll separately if already available (not required for Pages):
```bash
bundle install
bundle exec jekyll serve
```
Then open the shown URL. No paid API keys are required for the journal itself.

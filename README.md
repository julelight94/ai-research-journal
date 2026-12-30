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
sources:
  - title: "저자 — 자료 제목"
    url: "https://official.example"
    note: "자료 유형, 발표 날짜 및 제한점"
---
```
Game posts use the same path and Markdown contract with `section: game`, an explicit `game: "WoW Classic Forever"` (or verified game name), and `category: "게임 동향"` or `category: "게임 가이드"`. They appear in the Game section, archive, feed and sitemap. Do not repeat/extract other creators’ articles or video transcripts; use official facts and independently written analysis. Keep uncertain community claims labelled as unconfirmed.

Never include access keys, private chats or user data. Clearly label editorial Q&A as constructed discussion, not real researcher correspondence. Do not fabricate quotes or measurements. Use sources only after verification. No affiliate link can be displayed without authorization and verification.

## Monetization
`_data/monetization.yml` stores off-by-default public-only config. Keep both disabled on GitHub Pages unless host commercial policy is confirmed; migrate to a commercial-friendly static host and own/approved domain for AdSense if required. Never store secrets. Coupon/affiliate links must be actual approved account-generated links, with adjacent mandated disclosure and sponsored rel attribute. The operator clarified that the previously supplied link was a personal Coupang Rewards referral, not a Coupang Partners cash-affiliate link. It has been removed from the source entirely and must not be advertised as Partners or counted as cash revenue. The distinct disabled `personal_rewards` config is deliberately unused by templates and contains no links. For the explicitly authorized review proof only, the supplied Partners URL may be displayed on the single matching post with `affiliate: true` and `affiliate_key: g304-registration-proof`, when `coupang.review_proof_enabled` is true; general `coupang.enabled` remains false. The exact operator-provided official iframe is displayed once on that article and once on the homepage, guarded by `banner_enabled` and `homepage_banner_enabled`. The iframe uses the supplied source, dimensions and referrer policy; its external load is disclosed in the privacy statement. Never click the banner or affiliate URL for testing. This is for site registration review and does not assert approval. Do not add affiliates to other posts or activate broader placement until site approval and commercial-use hosting eligibility are verified. The privacy statement describes the proof link. Verify visible disclosure/rels from markup without opening or clicking tracking URLs. Do not claim bestseller status, price, benefits or conversion rates absent verified evidence. The ad client metadata hook is present; no Google ad script runs. Following actual account/site approval and any applicable CMP/privacy consent requirements, insert the official account's code into the template in a policy-compliant way and publish the account-generated ads.txt at the approved domain root. Update the privacy statement only to match the actual implementation. Never click test/live ads yourself.

## Local preview
Install Ruby/Jekyll separately if already available (not required for Pages):
```bash
bundle install
bundle exec jekyll serve
```
Then open the shown URL. No paid API keys are required for the journal itself.

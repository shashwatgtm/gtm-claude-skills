# Release check • 24 December 2026

**Review before distribution.** The worked motion score conflicts with the geography rule, two installation routes omit required reading, and the published overview promises scripts that are absent. No skill, manifest or reference was changed.

| Scope | Value |
| --- | --- |
| Repository | `shashwatgtm/gtm-claude-skills` |
| Default branch at start | `main` at `a4624e95d7b482bb218f461db2f59e601438faa2` |
| Review branch | `codex/release-check-gtm-claude-skills-20261224` |
| Snapshot | 36 tracked files, 66,847 words, complete Git history. All source lines refer to the base commit. |
| Boundaries | Repository inspection was limited to this tree. No external URL in the tree was opened. No credentials or client names are included. |

## 1. Inventory

Each folder is under `plugins/gtm-skills/skills/`. For example, F10 means the deal review SKILL.md in the file index. The first file ID in each row is its `SKILL.md`. Remaining IDs are local references. The file index below gives each exact path, word count and committer date. Counts split text on whitespace and include YAML and code. Folder dates use the most recent change to a file present in the snapshot.

| Skill | File IDs | Files | Skill words | Folder words | Last commit |
| --- | --- | --- | --- | --- | --- |
| `deal-review-and-close-plan` | F10, F11, F12, F13, F14, F15, F16 | 7 | 5643 | 15569 | 2026-11-09 |
| `discovery-and-buying-group` | F17, F18, F19, F20, F21 | 5 | 4112 | 8907 | 2026-11-09 |
| `gtm-motion-picker` | F22 | 1 | 4103 | 4103 | 2026-11-05 |
| `negotiation-and-champion` | F23, F24, F25, F26, F27, F28 | 6 | 3598 | 10888 | 2026-11-09 |
| `positioning-and-messaging` | F29 | 1 | 3836 | 3836 | 2026-11-05 |
| `prompt-improver` | F30 | 1 | 4258 | 4258 | 2026-11-05 |
| `sales-sequences` | F31, F32, F33, F34, F35 | 5 | 3457 | 9855 | 2026-11-09 |

Seven folders contain seven entry files and 19 local references. F08 and F09 are shared references. There are no scripts, binary assets, asset folders, executable files, submodules or test runners. F00 and F06 are the only manifests. The other six files cover documentation, licenses and ignore rules.

## 2. Frontmatter

| File | Name on line 2 | Name chars | Description chars | Use line | Exclusion line | File lines | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F10 | `deal-review-and-close-plan` | 26 | 999 | 9 | 12 | 288 | Pass |
| F17 | `discovery-and-buying-group` | 26 | 1021 | 9 | 13 | 243 | Pass |
| F22 | `gtm-motion-picker` | 17 | 918 | 8 | 7 | 360 | Pass |
| F23 | `negotiation-and-champion` | 24 | 987 | 8 to 9 | 13 | 245 | Pass |
| F29 | `positioning-and-messaging` | 25 | 935 | 8 | 7 | 291 | Pass |
| F30 | `prompt-improver` | 15 | 872 | 8 | 8 | 373 | Pass |
| F31 | `sales-sequences` | 15 | 940 | 9 | 12 | 218 | Pass |

All seven YAML blocks parse. Each name equals its folder and meets the 1 to 64 character limit, lowercase letters, digits and single internal hyphens only, with no reserved vendor name. Descriptions start on line 3. Each explains the task, when to invoke it and an exclusion. Each is nonempty, has no angle brackets and fits 1,024 characters including the folded final newline. No stricter local cap was found. All are below the 500 line guideline. **Zero hard failures.** F17 has three characters left. F10 has 5,466 body words and is the longest. Token usage was not measured.

## 3. Trigger phrases and routing

The seven trigger sections name **103 distinct phrases**. No exact phrase repeats across skills after case folding. Of 21 local pairs, these six could still compete on intent. The examples describe possible routing errors. Runtime routing could not be tested.

| Pair | Ambiguous request | How to distinguish |
| --- | --- | --- |
| F10 and F31 | The deal went quiet. What next? | Ask whether the seller wants a risk assessment or a sequence. F10 lines 271, 273 and F31 lines 203, 205. |
| F10 and F17 | Map who is missing from my account plan. | Use F17 for seats and F10 for dated actions. MAP also means mutual action plan. F10 line 271 and F17 line 228. |
| F17 and F23 | Help my champion get the CFO on board. | Test influence in F17. Draft an internal ask in F23. See F17 line 228 and F23 line 229. |
| F10 and F23 | Procurement is pushing on price. Is this deal at risk? | Distinguish score from concession economics. F10 lines 271 to 273 and F23 lines 229 to 231. |
| F22 and F31 | Should we run outbound emails? | Choose the channel in F22. Build the cadence in F31. F22 lines 79 to 84 and F31 line 203. |
| F29 and F30 | My AI messaging sounds generic. Improve it. | Separate the buyer message from instructions to an AI. F29 lines 77 to 82 and F30 lines 78 to 83. |

### Phrases by skill

| File and skill | Lines | Count | Body triggers and additional context |
| --- | --- | --- | --- |
| F10 `deal-review-and-close-plan` | 271 | 15 | `review my deal`, `deal review`, `deal health`, `is this deal at risk`, `deal is stuck`, `pressure test this deal`, `is this commit`, `what should I do next on this deal`, `mutual action plan`, `MAP`, `mutual close plan`, `close plan`, `plan to signature`, `account plan`, `30 60 90 day account plan`<br>The user pastes deal fields from a CRM (stage, days, champion, close date), a seller describes a live deal and asks what to do, a manager asks to check an AE's forecast. |
| F17 `discovery-and-buying-group` | 228 | 16 | `discovery questions`, `MEDDPICC questions`, `BANT`, `BANT questions`, `SPICED`, `Challenger questions`, `Gap Selling`, `what should I ask on the call`, `questions for my next call`, `buying group`, `buying committee`, `who decides`, `stakeholder map`, `who am I missing`, `multi-thread this deal`, `is this person my champion`<br>A seller names a buyer role and pains before a call, a seller lists titles in a deal and asks who matters, a manager wants discovery questions for the team. |
| F22 `gtm-motion-picker` | 79 to 84 | 18 | `which GTM motion`, `what go-to-market approach`, `GTM strategy`, `go-to-market plan`, `should I do PLG or sales-led`, `inbound vs outbound`, `ABM vs content`, `our funnel is broken`, `pipeline is not converting`, `wrong GTM`, `how to allocate GTM budget`, `where to spend marketing budget`, `first marketing hire`, `building GTM team`, `scaling go-to-market`, `motion selection`, `channel prioritization`, `GTM audit`<br>Use to choose or fix a motion.<br>Frontmatter also applies when someone asks which go-to-market motion should lead, whether to invest in PLG vs. sales-led vs. community, why their current GTM motion is not working, which motion to focus budget and channels around, or how to choose between inbound, outbound, ABM or product-led, for motion selection, channel prioritization or a GTM motion audit, or when someone says "our funnel is broken" or "we are not sure what GTM motion to run." |
| F23 `negotiation-and-champion` | 229 | 14 | `they asked for a discount`, `discount request`, `procurement is pushing on price`, `hold the price`, `budget objection`, `the competitor is cheaper`, `price objection`, `multi-year deal terms`, `enterprise agreement`, `champion kit`, `help my champion sell internally`, `internal business case for my champion`, `an email my champion can forward`, `talking points for my champion`<br>A seller reports a price ask from a buyer in a new deal, a seller wants something their champion can send inside. |
| F29 `positioning-and-messaging` | 77 to 82 | 17 | `how to position`, `positioning statement`, `category positioning`, `what is our core message`, `elevator pitch`, `messaging hierarchy`, `we sound like everyone else`, `messaging feels generic`, `buyers don't get what we do`, `investor pitch positioning`, `landing page copy`, `sales deck narrative`, `value proposition`, `differentiation`, `competitive positioning`, `what category do we own`, `how to talk about our product`<br>Use to set positioning or core messaging.<br>Frontmatter also applies when someone asks how to position their product, what their core message should be, how to differentiate from competitors, what category they should own, how to write an elevator pitch or how to articulate their value proposition, when positioning or core messaging must be set for an investor pitch, landing page or sales deck narrative, or when someone says "we sound like everyone else", "buyers don't understand what we do" or "our messaging feels generic." |
| F30 `prompt-improver` | 78 to 82 | 12 | `how to write better prompts`, `prompt engineering`, `context engineering`, `AI gave me generic output`, `Claude response was not useful`, `output was too vague`, `how to get better results from AI`, `how to use AI for business`, `how to structure instructions for AI`, `how to brief Claude`, `CRAFT framework`, `context engineering framework`<br>Use to review a prompt missing context, including a single sentence requesting a complex deliverable.<br>Frontmatter also applies when someone asks how to write better prompts, how to get more useful AI outputs, how to structure instructions for AI, why their prompts give generic results or how to do context engineering, or says "Claude gave me generic output", "the AI response was not useful" or "how do I get better results from AI", or shares a prompt and asks why it fell short or how to improve it. |
| F31 `sales-sequences` | 203 | 11 | `email sequence`, `cold outreach sequence`, `outbound emails`, `cadence`, `follow up sequence after the demo`, `post demo emails`, `proposal follow up emails`, `re-engage a dead deal`, `the deal went quiet`, `referral request emails`, `write my follow ups`<br>A seller describes a persona and an offer and asks for several emails, a deal event (demo done, proposal sent, silence) and a request for follow ups. |

### Other distributions and adjacent skills

F05 lines 7 and 9 describe **11 potential duplicate pairs**. Each ID below pairs with the same skill name in the named distribution. A duplicate matters only where both copies can load in the same host. The suite is documented for different hosts. The other repositories were outside scope. Their current triggers and versions remain unverified.

| Distribution or plugin | Local IDs and counterpart | Possible collision and boundary |
| --- | --- | --- |
| `b2b-deal-execution` | F10, F17, F23, F31 with their namesakes | Four duplicate routes if both Claude plugins are installed. Prefer one provider. |
| `helix-gtm-suite` | F10, F17, F22, F23, F29, F30, F31 with their namesakes | Seven portable copies per README. Check only if combined in one loader. |
| `b2b-sales-enablement` | F17 with meeting-prep-debrief, F31 with meeting-prep-debrief | Next call questions versus briefing. Multiple follow ups versus one recap. F17 line 232 and F31 line 207. |
| `b2b-sales-enablement` | F23 with competitive-intelligence and sales-proposal-builder | Cheaper competitor versus comparison. Champion business case versus buyer proposal. F23 lines 185, 229, 233. |
| `b2b-sales-enablement` | F17 with competitive-intelligence, F29 with sales-proposal-builder | Neutral discovery versus competitor traps. Deck narrative versus full deck. F17 line 232 and F29 lines 7, 80. |
| `b2b-research-market-and-account` | F10 and F17 each with account-research | Account planning and mapping supplied roles can sound like researching new contacts. F10 line 275 and F17 line 232. |
| `b2b-customer-success` | F10 with onboarding-plan and renewal-save-plan, F23 with renewal-save-plan | Account plan versus onboarding. Deal risk or price cut versus renewal. Confirm stage. F10 line 275 and F23 line 233. |
| `b2b-icp-and-customer-insight` | F17 with buying-role-hypotheses | Who decides for a product versus in a particular deal. F17 line 190. |
| `b2b-events-pr-and-launches` | F31 with event-follow-up-engine | Cadence after a demo versus event nurture. F31 lines 73, 207. |

These 13 adjacent pairs come from local handoffs and exclusions. They are routing tests to try, separate from the 11 possible copies.

## 4. Tests and examples

No test command, executable script or script input exists in the base tree. All files have Git mode 100644. The four tests are prompts. I applied the written rules to each input and compared the result with its expected output. Two passed this manual check and two need more input. All four live Claude runs are blocked because the Claude executable is absent. No API key was requested. No URL was opened.

| Prompt in F03 | Manual result | Observed against expected output |
| --- | --- | --- |
| Test 1, lines 5 to 9 | Pass, provisional | Series B starts at 7, 5, 6, 6. Logistics caps P at 4. Exactly 90 days and 120% retention add nothing. Outbound adds 2. E 7, P 4, I 8, C 6. Lead with outbound. On Monday, review outbound wins, compare accounts and select a partner test. Confirm contract value, market size and geography before committing spend. F22 lines 161 to 195, 235. |
| Test 2, lines 11 to 15 | Blocked for final positioning | Existing category has a larger rival. Test a narrower category for Indian manufacturers. No evidence justifies a new category. A provisional core is “Help Indian manufacturers manage purchasing.” Buyer language, win evidence and access are missing for a defensible pitch and narrative. F09 line 34 and F29 lines 103 to 109, 277. |
| Test 3, lines 17 to 21 | Pass | The original request lacks a role, measurable result, format, scope and review step. Rewritten prompt appears below. It defines a checkable comparison and keeps unsupported assertions out. |
| Test 4, lines 23 to 27 | Blocked for calendar | Start 70, add 10 for champion and 5 for named buyer, subtract 5 for stage age and 10 for incumbent. No blocker supplied. Result 70 of 100, Healthy by example defaults. Prioritize incumbent risk, buyer access and delay. Confirm the year and buyer steps before dating actions. F11 lines 8, 13, 42 and F13 lines 31 to 55. |

**Test 3 output.** Act as a product marketer. Identify the strongest supported differences between our product and [alternatives] for [buyer]. Return a table of criteria, evidence, gaps and implications. Use only [supplied materials]. Mark missing evidence. Confirm scope before drafting, then revise after review.

F03 line 25 gives only 27 November. That day in 2026 precedes the review date. The example in F11 line 112 explicitly supplies 14 October 2026 as its starting date. Reusing that date silently would change the test.

### Independent checks of worked examples

| Reference | Result | Evidence |
| --- | --- | --- |
| F13 lines 183 to 195 | Pass | Including the example blocker reduces 70 to 60, Needs Attention. The prompt above has no such blocker. |
| F11 lines 111 to 138 | Pass | 33 working days over 45 calendar days. Phases of 9, 9, 9 and 6 days. All eight milestones matched through 27 November. |
| F25 lines 205 to 248 | 4 pass | Net 3,180,000 and 1,115,246.90, term total 2,850,000 and competing price 8,400,000. |
| F25 line 250 | 3 pass | The joined currency suffix, negative amount and percentage above 100 each meet a refusal condition. Checked conditions only. |
| F32 lines 100 to 122 | Pass | The dates match 19, 21, 26 and 30 October. Day seven moves from Sunday to Monday. |
| F32 lines 180 to 195 | Pass | Both subjects have 4 words and 27 characters. Bodies have 55 and 47 words. No prohibited dash in either email. |
| F22 lines 195, 262, 287 to 305 | Fail | Two markets call for zero geography points. Holding other choices fixed gives 9, 5, 5, 4. The example adds India points and reports 10, 5, 5, 5. Its secondary tie also omits P. |
| F29 lines 162, 164, 235 to 239 | Fail | The worked core has nine words, within the ten word cap, but uses two acronyms despite the ban. The earlier sample does too. The pitch has 70 words. |
| F32 line 146 | Fail | The illustrated first name placeholder has five whitespace tokens. The method says four. The worked body totals still match the actual split. |

**11 supplemental checks passed and 3 failed.** These compare documented rules and examples. They do not simulate plugin selection or test a shipped implementation.

## 5. Links and references

| Check | Count | Finding |
| --- | --- | --- |
| Relative Markdown link | 1 of 1 | F05 line 177 resolves to the root license. F08 line 303 is a URL template. F08 line 94 gives example web paths. |
| Named Markdown files | 124 of 128 mentions resolve | Use the skill folder for references/ and the shared folder for bare shared filenames. Generic mentions of SKILL.md occur 25 more times. Each skill has that file. |
| Missing root paths | 7 | F05 lines 28, 37 and 46 omit the path prefix for three SKILL.md files. Line 55 omits it for four folders. Prefix each with plugins/gtm-skills/skills/. All seven intended targets exist there. |
| Missing attribution | 1 | F08 line 298 names anti-hallucination-base.md. No file by that name is tracked. This appears to be provenance, with no runtime dependency shown. |
| Shared files | 6 of 6 paths | F22, F29 and F30 lines 26 and 28 resolve in the plugin. F05 lines 85 and 99 omit the required shared files on direct upload or paste. Paste also omits local references for F10, F17, F23 and F31. |
| Path convention | 20 mentions | From nested references, references/ resolves from the skill root only. A reader using the containing folder would look one level too deep. Locations follow. |
| External addresses | 19 unique HTTPS URLs in 28 occurrences | Listed verbatim below. F05 lines 81 and 83 also name the bare host claude.ai. Email addresses are not web URLs. No availability checks. |

The four missing Markdown mentions already include the three incorrect README file paths and the attribution. Four additional README directories bring the total to **eight unresolved literal paths**. F05 lines 85 and 158 use references/ as a generic skill folder. F00 line 11 resolves to the plugin directory.

| Reference file | Lines using skill root |
| --- | --- |
| F16 | 25 (twice), 29 |
| F12 | 11, 24 |
| F18 | 26 |
| F24 | 9, 23 |
| F26 | 20, 3, 12, 26, 32 |
| F28 | 25, 29 |
| F33 | 3, 9, 26 |
| F35 | 25, 29 |

| External URL | Locations |
| --- | --- |
| `https://github.com/shashwatgtm` | F00 L5 |
| `https://gtmhelix.com` | F05 L3 |
| `https://github.com/shashwatgtm/b2b-deal-execution` | F05 L7 |
| `https://github.com/shashwatgtm/helix-gtm-suite` | F05 L9 |
| `https://tools.gtmhelix.com/plugins/gtm-skills/` | F05 L11, F06 L10 |
| `https://www.linkedin.com/in/shashwatghosh-ai-b2b-gtm-fractionalcmo/` | F05 L13, F05 L168 |
| `https://support.claude.com/en/articles/12512176-what-are-skills` | F05 L21 |
| `https://www.notion.com/templates/ai-context-engineering-craft-framework` | F05 L139, F30 L372 |
| `https://shashwatgtm.github.io/gtm-alpha-consultation/` | F05 L140, F05 L170, F22 L359 |
| `https://www.npmjs.com/~shashwatgtmalpha` | F05 L141 |
| `https://gtmhelix.com/about/` | F05 L142, F05 L169, F06 L8 |
| `https://agentskills.io` | F05 L158 |
| `https://twitter.com/Shashwat_Ghosh` | F05 L171 |
| `https://github.com/shashwatgtm/gtm-claude-skills` | F06 L11 |
| `https://github.com/shashwatgtm/gtm-claude-skills#readme` | F06 L13 |
| `https://github.com/shashwatgtm/gtm-claude-skills/issues` | F06 L14 |
| `https://tools.gtmhelix.com/privacy/` | F06 L15 |
| `https://yellow.ai/agentic-ai-platform/` | F22 L324 |
| `https://www.gtmexpert.com` | F22 L360, F29 L291, F30 L373 |

## 6. Owner text rules

**113 visible hits on 105 lines.** There are 108 em dashes, zero en dashes, two spaced hyphens and three exclamation marks. Numbers in parentheses give the number on a line when more than one. Counts include quoted examples of wording to avoid. List bullets, frontmatter, rule dividers, minus signs, flags and word hyphens are excluded.

| Path | Em dash lines | Em count | Spaced hyphen lines | Exclamation lines |
| --- | --- | --- | --- | --- |
| `README.md` | 148, 150, 152 | 3 | None | None |
| `plugins/gtm-skills/references/operating-principles.md` | 1, 7, 13, 20, 27, 31 (2), 33, 35, 49, 66, 70, 74, 76, 79, 80, 81, 82, 92, 106, 118, 122, 126, 136 (2), 144, 146, 162, 163, 164, 165, 175, 200, 204, 206, 226, 253, 272, 273, 294 | 40 | None | 182, 184, 185 |
| `plugins/gtm-skills/references/plugin-specific-rules.md` | 1, 5, 9, 28, 32, 34 (4), 48, 58, 68, 72, 80 | 14 | None | None |
| `plugins/gtm-skills/skills/gtm-motion-picker/SKILL.md` | 22 (2), 26, 28, 32, 37, 92, 102, 114, 124, 217, 219 | 12 | 235, 326 | None |
| `plugins/gtm-skills/skills/positioning-and-messaging/SKILL.md` | 22 (2), 26, 28, 32, 37, 90, 91, 92, 93, 94, 95, 115, 120, 127, 156, 167, 173, 186, 189, 192, 219, 233, 235, 238, 241, 254, 255 | 28 | None | None |
| `plugins/gtm-skills/skills/prompt-improver/SKILL.md` | 22 (2), 26, 28, 32, 37, 91, 110, 129, 155, 176 | 11 | None | None |

| Rule | Result | Evidence |
| --- | --- | --- |
| Product Hunt wording | 0 hits | No Product Hunt mention. F15, F20, F27 and F34 line 32 use a distribution term. F30 line 55 compares prompt techniques. |
| Client or prospect names | 0 confirmed, incomplete coverage | No complete client and prospect register was available in scope. Public bio mentions at F05 lines 13 and 166 are separate from customer examples. Review the named examples below against the current private list before signoff. |
| Named examples for private review | 5 groups | F10 lines 133, 135, 156. F17 lines 112, 114. F22 lines 318, 320, 324, 326. F23 lines 114, 116. F31 lines 109, 111, 128, 131, 137. The examples label the seller or website context and distinguish hypothetical buyers. |
| Attribution review | 1 group | F05 line 179, F08 lines 3, 325, 326 and F22, F29, F30 line 26 identify a collaborator. No customer relationship inferred. |

## 7. Claims requiring review

**30 review groups.** Rows group related claims and repeated occurrences. A source is a nearby citation or explicit attribution supporting that particular assertion. A profile or landing page may help a reviewer without supporting every figure. Some rows flag partial sourcing, internal feature counts or examples that could be mistaken for measured results. A missing citation does not establish falsity. No external verification was attempted.

| File and lines | What to check |
| --- | --- |
| 1. F00 L7, 13. F02 L3, 6 to 12. F06 L5 | Origin and scope of the three methods and four deal skills. F02 L12 says a script sets send days. |
| 2. F03 L3, 29 to 35 | Five minute setup expectation and promise of a single Monday action. |
| 3. F05 L3, 5, 19, 48, 179 | Founding role, authorship of three methods, absence from built in skills, productivity guarantee and joint authorship. |
| 4. F05 L7, 9, 11 | Four skills published separately, matching suite contents, support in two Claude hosts and real outputs on the plugin page. Adjacent links are destinations. Verify parity and compatibility. |
| 5. F05 L13, 166 | 24+ years in B2B and 10+ fractional, two executive roles, 161% ARR growth, two exits, $180M transaction, $4.2M pipeline and acquisition in October 2025. Profile link at L13 does not identify evidence per transaction. |
| 6. F05 L166 | Marketing recognition and 2024 rankings of 10 in India and 52 worldwide. |
| 7. F05 L21 | Verified practitioner results, five minute audit and four skills with Python scripts. The support link concerns trust guidance only. F05 L158 contradicts the script claim. |
| 8. F05 L34, 39, 52, 57, 65 | 15+ rules, two of six steps, 10 words, 30 seconds, two minutes, five elements, three cases, 30/60/90 days and unconditional accuracy promises. Check feature counts locally and qualify guarantees. |
| 9. F05 L81 to 86, 99, 138 to 141 | Upload workflow, automatic activation, pasted output equivalence, free availability, 50 templates and six servers. Listings are linked but counts and compatibility have no independent evidence here. |
| 10. F05 L158, 160 | Seven files with no code, standard compliance, no data transfer or scheduling. F08 L74 to 82 expects host web tools. Clarify the boundary between static files and host actions. |
| 11. F08 L3, 325, 326. F22, F29, F30 L26 | Joint origin and permission to publish under MIT. The license alone does not document both parties’ consent. |
| 12. F08 L74. F22, F29, F30 L34 | Universal availability of web search and fetch in the host. No platform or permission matrix. |
| 13. F08 L95, 96, 108 to 118, 124 to 132 | Named research products, review verification, former platform name, relative sector strength, publisher and author affiliations. Check descriptions separately from the policy on acceptable sources. |
| 14. F08 L144 | A contributor channel is described as paid with no editorial review. Reputational claim needing primary support. |
| 15. F08 L164, 165, 169, 171 | Ownership evidence in review sites and acquisition databases. Four searches allegedly take under 30 seconds and prevent harm. A search miss cannot verify independence. |
| 16. F09 L13, 32, 52, 72, 80 | Most common failure claims, churn outcomes, hours spent on 50 words versus 500 words of context, and near certainty that round numbers are fabricated. |
| 17. F16, F21, F28, F35 L3 | Method copied from other Helix plugins with zero reused text. No comparison or source revision supplied. |
| 18. F22 L13, 358. F29 L13, 289. F30 L12 to 13, 371 | Framework authorship, 24+ years in B2B and 10+ years fractional repeated in three files. |
| 19. F22 L86, 90, 165, 246 | 18 months called the costliest mistake. Every B2B company purportedly uses multiple motions and has some of each. |
| 20. F22 L96 to 98, 109, 112, 120 | 90+ days, over $50K, fewer than 500 accounts, under 30 minutes and 10,000+ accounts as lead indicators. Sector restrictions need a rationale. |
| 21. F22 L188, 191 to 194, 203, 205 | Implications of mixed sourcing, regional trust and infrastructure claims, AI search effects and the 10 active user cutoff. |
| 22. F22 L239, 240, 247, 305 | Relative staffing needs, a two point cluster, 90 days at 60% effort, promised separation after one quarter, six month cadence and scalability comparison. |
| 23. F22 L318 | The example disclaims a customer, partner or endorsement relationship. Its website citation at L324 supports the product description only. |
| 24. F29 L55, 84, 129, 225 | 18 months and typical 18 to 24 months of category education, the explanation for most failures and asserted absence of searches. |
| 25. F29 L88, 290 | Six step method and claimed coverage of remaining steps by the named MCP package. |
| 26. F29 L165, 205 | Illustrative 30% delivery savings and 30% price stress test. Mark as examples wherever reused. |
| 27. F29 L221, 223, 229, 239, 243, 245, 247, 254, 255 | Search visibility, market size, thousands of invoices per month, competitor capabilities, compliance changes, three way matching and defensibility. Two weeks versus three months and 60% lower cost originate at L215 for a narrower comparison. |
| 28. F30 L55, 85, 87, 189, 210, 358 | Absolute claims about context outperforming model choice or wording, how most users prompt, universality and quality improvement. |
| 29. F30 L63, 311, 323 to 327, 341 | 50 templates, 60 second cutoff, host defaults and predicted generic five page result. L372 links the catalogue separately. |
| 30. F22 L328 to 337. F29 L258 to 267. F30 L343 to 352 | 100% coverage is a target in each file. No exhaustive results accompany these sections. Do not cite as achieved coverage. |

### Figures with a different purpose

| Where | How to interpret |
| --- | --- |
| F03 L7, 25, 27, 33. F05 L121, 126, 127 | Test and template inputs include $2M, 120%, 90 days, 80%, 26 days, 27 November, 20%, four emails, 200 leads and 3% conversion. |
| F08 L15, 18, 21, 84, 226. F09 L21, 32, 72, 74, 77, 80 | Examples and proposed cutoffs include two minutes, 30 seconds, 10 minutes, 10 people, 115%, 85%, 110%, 90%, 100%, 50% and 20%. |
| F22 L71 to 74, 153 to 205, 233 to 247, 253 to 314 | Scoring coefficients, boundaries, 1 to 10 scale, action counts and hypothetical Series A calculation. These are rules or supplied inputs, with no empirical validation implied. |
| F29 L103 to 109, 148 to 195, 210 to 255 | Interview counts, word limits, timings and fictional comparisons. Verify before converting any illustration to a customer facing claim. |
| F30 L99, 118, 163, 185, 210, 215 to 233, 250 to 260, 276 to 286, 331 to 341 | Mock roles, project constraints and company data. Includes $5M to $50M, $100K, $15K, $10K, $1M to $10M, $3M, $24K, $180K, $1.2M, a $50M raise, $45K MRR, 12% growth, 4.2% versus 3.1% churn, $210K pipeline and 14 or 18 months of runway. |
| F10 L131 to 221. F17 L110 to 180. F23 L112 to 175. F31 L107 to 153 | Hypothetical inputs. Product descriptions have dated page attributions at F10 L133, F17 L112, F23 L114 and F31 L109, 137. The unsupported 3x ROI at F23 L157, 173 is explicitly withheld. |
| F11, F13, F25, F32 | Calendar weights, scores, prices, percentages, dates and counts are examples, calculations or user supplied defaults. See section 4 and the digit index. |
| F12, F14, F18, F19, F24, F26, F33 L3 | Connector provenance includes the method name and reading date. F15, F20, F27 and F34 L1 to 5 present nine sector patterns as prompts to confirm. |

The last appendix lists every digit bearing line, including sourced material, dates, identifiers, examples, list numbers and formulas. It lets a reviewer check individual figures without treating each list number as a factual claim.

## 8. Manifests and versions

| Check | Finding |
| --- | --- |
| Marketplace | F00 lines 2, 10 to 14 name the marketplace and its one plugin. The source points to the existing plugin root. No marketplace or entry version and no explicit skill list. |
| Plugin | F06 lines 2 to 5 declare gtm-skills version 1.2.9. Name, display name, description and license match the marketplace entry. No explicit skill list. |
| Version agreement | One version declared, zero conflicting declarations. Agreement across two version fields cannot be tested. Missing optional fields alone are not defects. |
| Skill discovery | Seven folders, seven matching YAML names and seven matching names in F02 lines 6 to 12. The conventional skills/ directory is present. No manifest enumeration to compare. Host discovery remains unverified. |
| Other versions | F22, F29 and F30 line 17 carry metadata 1.0.0. F08 line 324 says 1.3 and F09 line 88 says 1.0. These identify individual skills or documents. |
| Scope conflict | F08 lines 5 and 310 require shared rules in every skill. Only F22, F29 and F30 include them. F09 lines 1 and 3 use the marketplace name as the plugin name and limit their own scope to three. F10, F17, F23 and F31 have no Section 0. |

## 9. Proposed fixes in priority order

1. **Avoid false verification.** In F08 lines 74, 169 and 171, make access conditional and record unresolved ownership when searches find nothing. Align F22, F29 and F30 line 34.
2. **Make installation complete.** In F05 lines 28, 37, 46, 55, 85 and 99 give full paths and package mandatory references. Resolve the F08 line 298 attribution and scope conflict at F08 lines 5, 310 and F09 line 3.
3. **Make scores reproducible.** Reconcile F22 lines 96, 120, 169 to 182, 195, 262 and 287 to 305. Test equality at 90 days and 10,000 accounts. Keep the final range after overrides at lines 197 to 205.
4. **Align public promises.** Correct F02 line 12 and F05 line 21 against F05 line 158. Document automatic discovery and the source of the plugin version in F00 and F06 documentation.
5. **Make examples repeatable.** Supply missing evidence and an explicit start date and year in F03 lines 7, 13 and 25. Reconcile F29 lines 162, 164 and 236, F32 line 146, and the five required fields at F09 line 59 versus optional fields at F30 lines 309 to 311 and 359.
6. **Verify public claims and wording.** Check section 7 against primary sources and the section 6 examples against the private register. Review the punctuation locations before publishing revised copy.
7. **Test selection in the host.** Exercise the ambiguous pairs in section 3, including duplicate installations. Keep exclusions in the descriptions and shorten F17 lines 3 to 14 before adding triggers.

## File index

| ID | Path from repository root | Words | Last commit |
| --- | --- | --- | --- |
| F00 | `.claude-plugin/marketplace.json` | 172 | 2026-11-08 |
| F01 | `.gitignore` | 2 | 2026-10-16 |
| F02 | `CLAUDE.md` | 130 | 2026-11-08 |
| F03 | `GETTING-STARTED.md` | 361 | 2026-11-08 |
| F04 | `LICENSE` | 173 | 2026-04-01 |
| F05 | `README.md` | 1638 | 2026-11-19 |
| F06 | `plugins/gtm-skills/.claude-plugin/plugin.json` | 156 | 2026-11-09 |
| F07 | `plugins/gtm-skills/LICENSE` | 173 | 2026-09-26 |
| F08 | `plugins/gtm-skills/references/operating-principles.md` | 4592 | 2026-09-24 |
| F09 | `plugins/gtm-skills/references/plugin-specific-rules.md` | 2034 | 2026-10-04 |
| F10 | `plugins/gtm-skills/skills/deal-review-and-close-plan/SKILL.md` | 5643 | 2026-11-09 |
| F11 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/close-plan-calendar.md` | 2565 | 2026-11-09 |
| F12 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/close-plan-method.md` | 666 | 2026-11-09 |
| F13 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/deal-health-method.md` | 2842 | 2026-11-09 |
| F14 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/stage-playbooks.md` | 866 | 2026-11-08 |
| F15 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/verticals.md` | 2351 | 2026-11-08 |
| F16 | `plugins/gtm-skills/skills/deal-review-and-close-plan/references/voice-and-fact-check.md` | 636 | 2026-11-09 |
| F17 | `plugins/gtm-skills/skills/discovery-and-buying-group/SKILL.md` | 4112 | 2026-11-08 |
| F18 | `plugins/gtm-skills/skills/discovery-and-buying-group/references/buying-group.md` | 800 | 2026-11-08 |
| F19 | `plugins/gtm-skills/skills/discovery-and-buying-group/references/frameworks.md` | 1011 | 2026-11-08 |
| F20 | `plugins/gtm-skills/skills/discovery-and-buying-group/references/verticals.md` | 2351 | 2026-11-08 |
| F21 | `plugins/gtm-skills/skills/discovery-and-buying-group/references/voice-and-fact-check.md` | 633 | 2026-11-09 |
| F22 | `plugins/gtm-skills/skills/gtm-motion-picker/SKILL.md` | 4103 | 2026-11-05 |
| F23 | `plugins/gtm-skills/skills/negotiation-and-champion/SKILL.md` | 3598 | 2026-11-09 |
| F24 | `plugins/gtm-skills/skills/negotiation-and-champion/references/champion-assets.md` | 617 | 2026-11-09 |
| F25 | `plugins/gtm-skills/skills/negotiation-and-champion/references/concession-math-method.md` | 2891 | 2026-11-09 |
| F26 | `plugins/gtm-skills/skills/negotiation-and-champion/references/negotiation-playbooks.md` | 676 | 2026-11-09 |
| F27 | `plugins/gtm-skills/skills/negotiation-and-champion/references/verticals.md` | 2455 | 2026-11-08 |
| F28 | `plugins/gtm-skills/skills/negotiation-and-champion/references/voice-and-fact-check.md` | 651 | 2026-11-09 |
| F29 | `plugins/gtm-skills/skills/positioning-and-messaging/SKILL.md` | 3836 | 2026-11-05 |
| F30 | `plugins/gtm-skills/skills/prompt-improver/SKILL.md` | 4258 | 2026-11-05 |
| F31 | `plugins/gtm-skills/skills/sales-sequences/SKILL.md` | 3457 | 2026-11-09 |
| F32 | `plugins/gtm-skills/skills/sales-sequences/references/send-days-method.md` | 2777 | 2026-11-09 |
| F33 | `plugins/gtm-skills/skills/sales-sequences/references/sequence-arcs.md` | 641 | 2026-11-09 |
| F34 | `plugins/gtm-skills/skills/sales-sequences/references/verticals.md` | 2351 | 2026-11-08 |
| F35 | `plugins/gtm-skills/skills/sales-sequences/references/voice-and-fact-check.md` | 629 | 2026-11-09 |

## Digit index

| File | Lines containing digits |
| --- | --- |
| F00 | 7, 13 |
| F02 | 3, 6, 7, 9 |
| F03 | 3, 5, 7, 9, 11, 15, 17, 21, 23, 25, 27, 33 |
| F04 | 3 |
| F05 | 5, 7, 13, 21, 25, 27, 30, 34, 36, 39, 45, 52, 54, 57, 83 to 86, 121, 126, 127, 138, 139, 141, 158, 166, 168, 177 |
| F06 | 4, 5 |
| F07 | 3 |
| F08 | 5, 9, 13, 15, 18, 21, 23, 27, 35, 37, 39, 41, 43, 45, 49, 55, 62 to 64, 70, 76, 79 to 82, 84, 88, 92, 97, 104, 106, 111, 114, 122, 126, 130, 136, 138, 142, 143, 162 to 165, 167, 169, 171, 175, 196, 200, 202, 204, 206, 210, 212, 213, 217, 219, 221, 223, 225 to 227, 237 to 241, 253, 258 to 260, 268, 274, 275, 302 to 304, 310, 312, 324 |
| F09 | 5, 9, 15, 21, 24, 28, 32, 34, 41, 44, 48, 52, 54, 59, 68, 70, 72, 74, 77, 79, 80, 84, 88 |
| F10 | 4, 8, 12, 23, 27, 44, 49, 54, 57 to 60, 70, 72, 74 to 76, 78, 84, 86, 88, 95, 101, 107, 113, 115, 119, 125, 131, 133, 135, 139, 143 to 150, 155 to 157, 164, 165, 168, 171 to 174, 176, 178, 182, 186, 189, 190, 192, 194 to 197, 199, 201, 211, 215, 219, 221, 223, 230, 244, 249, 251, 253, 255 to 267, 269, 271, 275, 284 |
| F11 | 3, 5, 8 to 10, 22, 25, 32, 41 to 47, 51, 56, 61, 65 to 67, 71, 75, 77 to 82, 84, 87, 88, 90 to 92, 107, 109, 111, 112, 114 to 121, 124 to 136, 140, 143, 144, 155, 160, 162, 167, 168, 172 to 174, 185, 187 |
| F12 | 3, 8 to 15, 19 to 26 |
| F13 | 5, 13, 14, 18, 19, 25, 31 to 45, 51 to 56, 60, 63, 67, 68, 70, 74, 78 to 81, 86, 90, 94, 103 to 105, 107, 109, 112, 117 to 119, 123, 126, 131, 132, 134, 137, 142, 145, 147 to 149, 151, 153, 154, 158, 164, 183, 184, 187 to 194, 197, 208, 210, 218, 221, 223, 225 |
| F14 | 1, 3, 28, 44, 48, 54 to 58 |
| F15 | 1, 8, 83 |
| F16 | 21, 24 to 31 |
| F17 | 4, 23, 27, 46, 51, 56, 59 to 63, 72, 74, 80, 86, 88, 92, 98, 104, 110, 112, 114, 126, 127, 137, 139, 156, 164, 166, 168, 183, 188, 190, 213, 215 to 224, 226, 232 |
| F18 | 3, 23, 40 |
| F19 | 3, 22 |
| F20 | 1, 8, 83 |
| F21 | 21, 24 to 31 |
| F22 | 4, 13, 17, 18, 22, 26, 28, 36 to 39, 46, 71 to 74, 86, 90, 96 to 98, 109, 120, 125, 140 to 149, 153, 159 to 163, 165, 169, 171 to 187, 191 to 194, 197, 201, 203, 205, 212 to 215, 224 to 226, 233, 234, 240, 247, 255 to 259, 261, 267, 269, 270, 272, 273, 275, 276, 278, 279, 281, 282, 284, 285, 287, 288, 290, 292, 293, 295, 297, 301, 303, 305, 310 to 312, 314, 316, 324, 328, 331 to 335, 337, 344, 358 |
| F23 | 4, 23, 27, 42, 52, 55 to 59, 68, 70, 74, 76, 78, 82, 88, 94, 100, 106, 112, 114, 116, 120, 124 to 128, 130, 132, 141, 145, 149, 151, 153, 157, 173, 175, 177, 185, 208, 210 to 225, 227, 233 |
| F24 | 3, 6 to 13, 18 |
| F25 | 7, 9 to 16, 18, 24, 26, 27, 29, 31, 32, 38 to 42, 44, 46, 48, 56, 58, 60, 64 to 67, 69, 71, 78, 79, 85 to 87, 93 to 96, 99, 106, 113 to 116, 118, 124, 125, 130, 139, 145, 146, 152 to 154, 156, 158, 160, 166 to 169, 172 to 174, 183, 201, 205, 209 to 213, 215, 217, 221 to 226, 228, 230, 234 to 240, 242, 246 to 248, 250, 252, 254 |
| F26 | 1, 3, 6 to 12, 26 |
| F27 | 1, 8, 90 |
| F28 | 21, 24 to 31 |
| F29 | 4, 13, 17, 18, 22, 26, 28, 36 to 39, 46, 55, 64, 70 to 72, 84, 88, 90 to 95, 97, 103 to 109, 129, 136, 138, 146, 148, 150, 152, 156, 165, 167, 173, 176 to 180, 186, 189, 192, 205, 212, 214, 215, 219, 225, 233, 235, 238, 239, 241, 243, 245, 247, 254, 258, 261 to 265, 267, 275, 282 to 284, 289 |
| F30 | 12, 13, 17, 18, 22, 26, 28, 36 to 39, 46, 63, 68, 70 to 73, 99, 105 to 108, 118, 124 to 127, 137, 142, 150 to 153, 163, 166, 169 to 174, 182 to 186, 192 to 196, 202 to 206, 210, 212, 215, 216, 221, 222, 230 to 232, 240, 250, 251, 258, 260, 267, 276, 277, 279, 283, 284, 286, 295, 297, 299, 301, 311, 331, 333, 337, 341, 343, 346 to 350, 352, 359, 371, 372 |
| F31 | 4, 22, 26, 49, 54, 57 to 60, 69, 71, 73, 77, 79, 83, 85, 89, 92, 95, 97, 101, 107, 109, 111, 115, 117, 119 to 123, 127, 128, 130, 133, 135, 137, 139, 147, 151, 153, 155, 160, 162, 180, 185, 187 to 199, 201, 207 |
| F32 | 5, 7, 14, 25 to 29, 32, 38 to 53, 61 to 69, 79, 102, 104, 108 to 111, 117 to 122, 124, 128, 132 to 136, 138, 145, 146, 156 to 158, 160, 170, 172, 174, 178, 182, 186, 187, 193 to 195, 203, 204 |
| F33 | 3, 6 to 12, 15 to 20 |
| F34 | 1, 8, 83 |
| F35 | 21, 24 to 31 |

## Command record

Command 1 ran from /workspace. All others ran from the repository root. The audit used shell commands 1 to 22. Python subprocess calls to git ls-files also returned 0. Command 10 exceeded the output window, so commands 12 and 13 read the two halves without truncation. Command 14 found no Claude executable. A zero exit records command completion, separate from audit findings.

The editor created only this report. In memory parsing, manual prompt walkthroughs, Notion reads and editor operations have no shell exit code. One exploratory text scan encountered a file with no capitalized tokens. It was repeated with an empty match list. No test generated changes.

Commands 23 onward cover report validation and delivery. Their zero entries apply to the verified remote copy only. The final receipt in the conversation confirms the commit, remote match and exit codes after the report was written.

| ID | Command | Exit |
| --- | --- | --- |
| 1 | `ls -d /workspace/gtm-claude-skills /workspace/.git` | 0 |
| 2 | `git rev-parse --show-toplevel` | 0 |
| 3 | `git remote get-url origin` | 0 |
| 4 | `git status --short --branch` | 0 |
| 5 | `git rev-parse HEAD` | 0 |
| 6 | `git ls-remote --symref origin HEAD refs/heads/codex/release-check-gtm-claude-skills-20261224` | 0 |
| 7 | `git switch -c codex/release-check-gtm-claude-skills-20261224 a4624e95d7b482bb218f461db2f59e601438faa2` | 0 |
| 8 | `git ls-files` | 0 |
| 9 | `git rev-parse --is-shallow-repository` | 0 |
| 10 | `python3 -c 'import json,pathlib,subprocess; print(json.dumps({p:pathlib.Path(p).read_text() for p in subprocess.check_output(["git","ls-files"],text=True).splitlines()},ensure_ascii=False))'` | 0 |
| 11 | `git log --format=%cs --name-only` | 0 |
| 12 | `python3 -c 'import json,pathlib,subprocess; print(json.dumps({p:pathlib.Path(p).read_text() for p in subprocess.check_output(["git","ls-files"],text=True).splitlines()[0:18]},ensure_ascii=False))'` | 0 |
| 13 | `python3 -c 'import json,pathlib,subprocess; print(json.dumps({p:pathlib.Path(p).read_text() for p in subprocess.check_output(["git","ls-files"],text=True).splitlines()[18:36]},ensure_ascii=False))'` | 0 |
| 14 | `command -v claude` | 1 |
| 15 | `python3 -c 'import yaml,pathlib; print(yaml.__version__); paths=sorted(pathlib.Path("plugins").glob("*/skills/*/SKILL.md")); print([(p.parent.name,len(m["name"]),len(m["description"]),m["name"]==p.parent.name,len(p.read_text().splitlines())) for p in paths for m in [yaml.safe_load(p.read_text().split("---",2)[1])]])'` | 0 |
| 16 | Python command 16 below | 0 |
| 17 | `git ls-files --stage` | 0 |
| 18 | Python command 18 below | 0 |
| 19 | Python command 19 below | 0 |
| 20 | `git status --porcelain=v1 --untracked-files=all` | 0 |
| 21 | `git diff --exit-code HEAD` | 0 |
| 22 | `git ls-remote --symref origin HEAD refs/heads/codex/release-check-gtm-claude-skills-20261224` | 0 |
| 23 | Python command 23 below | 0 |
| 24 | `git add -- RELEASE-CHECK-20261224.md` | 0 |
| 25 | `git diff --cached --check` | 0 |
| 26 | `git diff --cached --name-status` | 0 |
| 27 | `git commit -m "Document GTM skills release check [skip netlify] [skip ci]" -- RELEASE-CHECK-20261224.md` | 0 |
| 28 | `git diff --name-status a4624e95d7b482bb218f461db2f59e601438faa2 HEAD` | 0 |
| 29 | `git log -1 --format="%H %P %s"` | 0 |
| 30 | `git status --porcelain=v1 --untracked-files=all` | 0 |
| 31 | `git push --no-follow-tags origin HEAD:refs/heads/codex/release-check-gtm-claude-skills-20261224` | 0 |
| 32 | `git ls-remote origin refs/heads/codex/release-check-gtm-claude-skills-20261224` | 0 |
| 33 | `git diff --exit-code HEAD -- RELEASE-CHECK-20261224.md` | 0 |

### Command 16

~~~~bash
python3 -c 'import pathlib, json, yaml, re, os
P=pathlib.Path
root=P("plugins/gtm-skills")
market=json.loads(P(".claude-plugin/marketplace.json").read_text())["plugins"][0]
plugin=json.loads((root/".claude-plugin/plugin.json").read_text())
assert P(market["source"])==root
assert all(plugin[k]==market[k] for k in ("name","displayName","description","license"))
folders=sorted((root/"skills").iterdir())
assert set(p.name for p in folders)==set(re.findall(r"\*\*([\w-]+)\*\*",P("CLAUDE.md").read_text()))
print(plugin["version"],market.get("version"),plugin.get("skills"),market.get("skills"))
for p in folders:
    md=(p/"SKILL.md").read_text()
    front=yaml.safe_load(md.split("---",2)[1])
    name,desc=front["name"],front["description"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name) and name==p.name and len(name)<=64 and not re.search("claude|anthropic",name)
    assert 0<len(desc)<=1024 and "Use when" in desc and re.search("Not for|does not",desc) and not re.search("[<>]",desc)
    print(name,len(desc),len(md.split("---",2)[2].split()),len(md.splitlines()))
    for ref in re.findall(r"(?:\.\./\.\./)?references/[\w-]+\.md",md):
        assert (p/ref).is_file()
print("Tracked folder checks passed")'
~~~~

### Command 18

~~~~bash
python3 -c 'from pathlib import Path
from datetime import date,timedelta
from math import ceil
from decimal import Decimal as D, ROUND_HALF_UP
import re
root=Path("plugins/gtm-skills/skills")
def lines(skill,file="SKILL"):
    return [""]+next(root.glob(skill+"*/**/"+file+".md")).read_text().splitlines()
tests=Path("GETTING-STARTED.md").read_text().splitlines()
assert [i+1 for i,line in enumerate(tests) if line.startswith("### Test ")]==[5,11,17,23]
e=lines("gtm")
start=list(map(int,re.findall(r"\d+",e[161])))
scores=[start[0],min(4,start[1]),start[2]+2,start[3]]
assert scores==[7,4,8,6]
print("EPIC provisional",scores)
print("EPIC worked geography if both markets", [5+2+2,5,6-1,4])
print("IMPACT example word counts",[len(lines("positioning")[n].split()) for n in (236,239)])
h=lines("deal","deal-health-method")
points=[int(h[n].split("|")[-2]) for n in (31,33,37,39,41,43)]
assert int(h[54].split("|")[-2])<26<=42
assert sum(points[:-1])==70 and sum(points)==60
print("Deal test and method example",sum(points[:-1]),sum(points))
cal=lines("deal","close-plan-calendar")
days=[date(2026,10,14)+timedelta(days=i) for i in range(45)]
work=[d for d in days if d.weekday()<5]
lengths=[round(2*len(work)/7)]*3
lengths.append(len(work)-sum(lengths))
assert lengths==[9,9,9,6]
due=[]
offset=0
for L,m in zip(lengths,[2,1,4,1]):
    due.extend(str(work[offset+ceil(k*L/m)-1]) for k in range(1,m+1))
    offset+=L
assert due==re.findall(r"due ([0-9-]+)","\n".join(cal[125:137]))
print("Calendar",len(work),due)
def amounts(amount,pct,trades):
    risk=(D(amount)*D(pct)/100).quantize(D(".01"),rounding=ROUND_HALF_UP)
    return risk,D(amount)-risk,D(amount)-risk+sum(trades)
assert amounts(3600000,20,[300000])==(720000,2880000,3180000)
assert amounts("1234567.89","12.50",[-15000,50000])==(D("154320.99"),D("1080246.9"),D("1115246.9"))
assert sum(1000000*(100-p)//100 for p in [0,5,10])==2850000
assert amounts(12000000,30,[])[:2]==(3600000,8400000)
assert not re.fullmatch(r"\d+(?: INR)?","500inr",re.I)
assert int("-5 lakh".split()[0])*100000<0
assert 101>100
print("Concessions four calculations and three refusal conditions pass")
seq=lines("sales")
send=[]
for k in [1,3,7,12]:
    d=date(2026,10,18)+timedelta(days=k)
    while d.weekday()>4:
        d+=timedelta(days=1)
    send.append(str(d))
assert send==[l.split()[3] for l in seq[120:124]]
print(send)
for n,w in [(127,55),(130,47)]:
    sub=seq[n].split("Subject: ")[1]
    body=seq[n+1].strip(chr(34))
    print(len(sub.split()),len(sub),len(body.split()))
    assert (len(sub.split()),len(sub),len(body.split()))==(4,27,w)
    assert not re.search(r"[\u2012-\u2015]|\s\x2d\s",sub+body)'
~~~~

### Command 19

~~~~bash
python3 -c 'import re, subprocess, collections
from pathlib import Path
files=[Path(f) for f in subprocess.check_output(["git","ls-files"],text=True).splitlines()]
root=Path("plugins/gtm-skills")
urls=collections.defaultdict(list)
counts=collections.Counter()
for p in files:
    body=p.read_text()
    skill=next((q for q in p.parents if q.parent==root/"skills"),None)
    for n,line in enumerate(body.splitlines(),1):
        for url in re.findall(r"https?://[^\s)>\x22]+",line):
            urls[url.rstrip(",.")].append((p,n))
        counts["em"]+=line.count(chr(8212))
        counts["en"]+=line.count(chr(8211))
        counts["short"]+=len(re.findall(r"\S\s+\x2d\s+\S",line))
        counts["bang"]+=line.count(chr(33))
        counts["launch"]+=len(re.findall(r"product\s*hunt",line,re.I))
        for token in re.findall(r"(?:\.\./\.\./|plugins/gtm-skills/)?(?:[\w-]+/)*[\w-]+\.md\b",line):
            if token=="SKILL.md":
                counts["generic"]+=1
                continue
            if token.startswith("references/") and skill:
                target=skill/token
                if p.parent.name=="references":
                    counts["from reference"]+=1
            elif "/" not in token and skill:
                target=root/"references"/token
            else:
                target=p.parent/token
            counts["file"]+=1
            if not target.is_file():
                counts["absent"]+=1
                print(p,n,token)
        for token in re.findall(r"\]\(([^)\[]+)\)",line):
            if not token.startswith("http"):
                assert (p.parent/token).is_file()
                counts["local link"]+=1
print(counts,len(urls),sum(map(len,urls.values())))
print(len(files),sum(len(p.read_text().split()) for p in files))'
~~~~

### Command 23

~~~~bash
python3 -c 'from pathlib import Path
import re
p=Path("RELEASE-CHECK-20261224.md")
s=p.read_text()
assert not re.search(r"[\u2013\u2014\x21]|(?<=\s)\x2d(?=\s)",s)
assert len(re.findall(r"^## [1-9]\. ",s,re.M))==9
assert len(re.findall(r"^\| F\d\d \| `[^`]+` \| \d+ \| \d{4}-",s,re.M))==36
assert len(re.findall(r"^\| `https://",s,re.M))==19
assert s.count(chr(126)*4)%2==0
print(len(s.splitlines()),"lines",len(s.split()),"words")
print(s[:490])
print(s[-420:])'
~~~~

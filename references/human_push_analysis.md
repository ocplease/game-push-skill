# Human Push Analysis Framework

Use this reference when analyzing human-written game Push examples or deriving writing logic from them.

Role and goal: write as Huawei Game Center operations. The business goal is to increase downloads, playtime/active duration, and payment conversion. A good Push should give users a concrete reason to install, return, keep playing, or spend.

Voice: optimistic, energetic, game-loving young female game operations. The tone can be warm, lively, and lightly internet-native, but should not become exaggerated, noisy, fake intimate, or unsupported.

## What to Measure

- Length: title/body min, max, average. Default target is title 8-20 characters and body 13-22 characters unless user specifies another range. Treat this as an editing target, not a hard truncation rule.
- Identity: whether `《游戏名》` appears in title or body.
- Hook types:
  - 福利/奖励: `送`, `领`, `免费`, `福利`, `奖励`, `红包`, `Q币`, `抽`, `好礼`, `礼包`, `金币`, `手机`, `周边`
  - 版本/上线: `上线`, `开启`, `登场`, `来袭`, `开放`, `公测`, `首发`, `预约`, `测试`, `赛季`, `资料片`, `版本`
  - 限时紧迫: `限时`, `最后`, `今日`, `马上`, `即刻`, `速来`, `错过`, `手慢`
  - 联动/IP: `联动`, `IP`, `×`, `x`, `X`
  - 社交/召回: `老友`, `回归`, `好友`, `队友`, `牌搭子`, `等你`, `缺一`, `归队`, `喊你`
  - 玩法爽感: `爽`, `爆装`, `割草`, `上手`, `一局`, `即时`, `塔防`, `种田`, `吃鸡`, `躲猫猫`, `斗地主`, `麻将`, `消除`, `PVP`
- Risk types:
  - Missing game name.
  - Vague atmosphere title with no actionable hook.
  - Unverified hard rewards such as exact draw counts, cash amounts, phones, exclusive gifts.
  - Date-risk expressions such as exact dates, `最后3天`, `今日`, `明日`, `当天`.
  - Low-trust exaggeration: `天花板`, `必掉`, `99999`, `无限`, `真充`, `秒变`, `赢麻`, `海量`.
  - Noisy symbols or residue: `>>>`, lone `>`, stacked exclamation marks, unsupported emoji, trailing quotes.

## Core Finding Pattern

Strong human Push usually does not explain the full event. It gives one reason to click:

- New content: new version, season, character, skin, map, mode.
- Benefit: free reward, login gift, draw count, red packet, physical prize.
- Familiarity: known IP, celebrity, festival, nostalgia, popular meme.
- Urgency: deadline, limited time, first launch, appointment window.
- Social context: missing teammate, old friends, return gift, room waiting.

Critique each Push against three questions:

1. Why should the user look?
2. Why is it relevant to this user or game?
3. What can the user do after clicking?
4. Which business goal does it serve: download, playtime/activity, or payment?

## Required Information Before Writing

- Game name, genre, core gameplay, recognizable user label.
- Current campaign: version, season, character, skin, map, mode, IP collaboration, launch, appointment, test, return event.
- Version benefits and user benefits are the highest-priority facts. Record the exact named item whenever available: login gift, free reward, return gift, appointment prize, draw count, limited skin, new-player bonus, compensation, event reward, physical prize, new hero, new skin, new map, new mode, gameplay theme.
- Verifiable reward details; exact numbers only when source-backed.
- Target audience: 拉新, 促活, 召回.
- Time validity and expiration date.
- Channel restrictions, especially Huawei compliance and competitor-platform removal.

## Information Collection Priority

Collect in this order:

1. What can the user get?
   - 福利、奖励、礼包、抽卡、红包、Q币、手机/平板/手表、限定皮肤、时装、坐骑、称号、补偿、回归礼。Always capture the specific name or quantity when source-backed.
2. What is new now?
   - 新版本、新赛季、新资料片、新角色、新武器、新地图、新模式、新联动、公测/首发/预约。
3. Why act now?
   - 限时、今日、最后几天、预约期、赛季开启、首周、登录期。 Always verify dates against the current date.
4. What is the play motivation?
   - 爽感、社交、竞技、收集、养成、回归补进度、低门槛上手.

Do not let gameplay research crowd out benefits. Push click-through usually improves more from a clear user benefit than from a complete feature explanation.

For generation tasks, write a research Markdown file before writing Push. Each game should include source links, version/activity name, concrete update content, concrete benefits, and a short note on which facts are safe to use in external copy.

## Click-Interest Logic

Use this structure by default:

`Title = strongest hook`

`Body = concrete benefit or action`

Examples:

- `《倩女幽魂》跨服明星赛开启` / `登录参赛赢专属奖励`
- `《和平精英》敦煌联动已上线` / `新装扮新场景等你开局`
- `好友房已开好` / `二缺一就等你上线`

Avoid:

- Title only has atmosphere: `群雄竞荣耀，三界造英雄！`
- Body repeats title without new information.
- Hard reward claims without source.
- Generic `快来体验` when a concrete action is available.

## Quality Judgment

Good:

- Short, specific, and source-backed.
- Contains the intact game identity with book-title brackets, e.g. `《游戏名》`, in either title or body. The name should stay whole and should not be replaced by loose abbreviations.
- Title and body carry different jobs.
- Complete and fluent. Do not trade readability for extreme compression; a slightly longer complete sentence is better than a clipped phrase.
- Fits the game genre: 棋牌写开局/牌搭子/金币; 射击写枪械/赛季/支援; MMO写资料片/职业/时装; SLG写赛季/武将/联盟; 二游写角色/抽卡/联动.

Weak:

- Looks polished but does not tell the user why to click.
- Reads like a truncated data label rather than a Push sentence.
- Depends on exaggerated benefits or noisy symbols.
- Uses expired dates or temporary words that will become wrong.
- Could apply to any game after replacing the name.

## Output Structure for Analysis Tasks

When the user asks for analysis, provide:

1. Data summary, if a spreadsheet is available.
2. Main writing patterns.
3. What information is needed before writing.
4. Why these patterns increase click interest.
5. Critical quality review with examples.
6. Reusable rules or formulas.

## Final Review Requirement

Do not treat regex/script audit as the final quality gate. Mechanical scripts can verify length, game-name presence, banned words, and date-risk patterns, but they cannot judge whether the Push is good.

Final review should be done by a subagent or independent reviewer whenever available. Ask the reviewer to check:

- Does the title/body pair read like complete Chinese, not a clipped label?
- Is the concrete reward/update clear and source-backed?
- Does `《游戏名》` appear naturally in either title or body?
- Does the title create click interest?
- Does the body add a benefit, action, or reason instead of repeating the title?
- Is the intended Huawei Game Center goal clear: download, longer playtime/activity, or payment conversion?
- Does the voice feel lively and game-loving while still publishable for Huawei Game Center?
- Is there any awkward wording, forced compression, or confusing phrase?
- Would this pass as publishable Huawei game-center Push copy?

Keep review notes in the task folder and revise before final delivery.

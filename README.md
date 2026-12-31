# claude-skills

Claude Code plugins by ThorstenWeberGER. Each plugin has its own page with the details.

## get-it-done

[![get-it-done: from idea to Done, on one shared board](docs/get-it-done-banner.png)](get-it-done/README.md)

Runs small app projects on a Jira-like board, with Claude doing the work. You plan and discuss every ticket on a Claude Whiteboard; agents check, build and review each ticket. **[Read more](get-it-done/README.md)**

## linkedin-posts

[![linkedin-posts: from your work to a LinkedIn post](docs/linkedin-posts-banner.png)](linkedin-posts/README.md)

Turns your work into LinkedIn posts with PDF carousels. Seven steps with a stop after each: ideas with a storyline, drafts with a story check, an editor review, a ChatGPT round for the post and its carousel brief, a fact check, the carousel and the commit. A second command reviews posts you already have, a third plans when they go live and names the files after the date. **[Read more](linkedin-posts/README.md)**

## improve-skill-in-rounds

[![improve-skill-in-rounds: better skills, tested, not guessed](docs/improve-skill-in-rounds-banner.png)](improve-skill-in-rounds/README.md)

Improves an existing Claude skill with tests instead of opinion. Claude tests it on realistic requests, has a separate agent grade the results, fixes the cause of each failure and repeats until the goal is reached. **[Read more](improve-skill-in-rounds/README.md)**

## clear-writing

[![clear-writing: a sub-editor for every draft](clear-writing/docs/hero-banner.png)](clear-writing/README.md)

Writes and edits clear English prose: emails, management summaries, client notes, articles and docs. A script then checks that the rules were applied. For LinkedIn posts, use linkedin-posts, which takes your voice and the writing rules from this plugin. **[Read more](clear-writing/README.md)**

## Install

Add this repo as a marketplace once, then install the plugins you want.

### On claude.ai

Use this for Claude Code sessions in the cloud.

1. Open your plugin settings on claude.ai.
2. Add the marketplace `ThorstenWeberGER/claude-skills`. Leave "Sync automatically" on.
3. Add the plugins you want: **Get it done**, **linkedin-posts**, **improve-skill-in-rounds**, **clear-writing**. Each then shows "Added".

New cloud sessions load the plugins from your account.

### On your computer

Use this for Claude Code on your own machine.

```
/plugin marketplace add ThorstenWeberGER/claude-skills
/plugin install get-it-done@claude-skills
/plugin install linkedin-posts@claude-skills
/plugin install improve-skill-in-rounds@claude-skills
/plugin install clear-writing@claude-skills
```

Then restart Claude Code. To update later, run `/plugin marketplace update claude-skills`, then `/plugin update <plugin>@claude-skills`.

## Banners

Each plugin's banner is `docs/<plugin>-banner.png`, except clear-writing, which keeps its own in `clear-writing/docs/`. To change one, edit `docs/<plugin>-banner.html` and run `python docs/render_banner.py <plugin>`. That script needs Playwright.

## Licence

MIT, see [LICENSE](LICENSE). `clear-writing/` has its own [LICENSE](clear-writing/LICENSE), also MIT, with the notice of blader/humanizer. One exception: `get-it-done/skills/karpathy-guidelines/` is an unchanged copy of the skill by forrestchang, from [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), also MIT. Its source and licence sit next to it. `linkedin-posts/skills/story-check/references/` adapts parts of two public skills, story-review by haowjy (Apache-2.0) and story-analysis by jwynia (MIT); see `linkedin-posts/skills/story-check/NOTICE.md`.

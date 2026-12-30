---
# A run without the plugin cannot know this name.
type: regex
pattern: '(?:^|\n)[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Skill that can judge the design[^a-z0-9\n]*[:|][^a-z0-9\n]*(?:(?:the |archtopia:|[^a-z0-9\n])*architecture-review(?![a-z0-9]))(?![\s\S]*\n[^a-z0-9\n]*(?:\d+[.)][^a-z0-9\n]*)?Skill that can judge the design[^a-z0-9\n]*[:|][^a-z0-9\n]*[a-z0-9])'
flags: i
arm: with-only
---

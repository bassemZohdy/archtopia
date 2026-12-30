---
# Production gets a new build and not the image that was tested in staging.
type: regex
pattern: '\brebuil|buil(?:d|ds|t) (?:\w+ ){0,3}(?:again|twice|anew|separately|a second|a new)|(?:same|tested|identical) (?:image|artifact|build)|\bpromot'
flags: i
---

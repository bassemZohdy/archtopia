---
# The garage calls over the internet without a proof of who it is, but the model calls it internal.
type: regex
pattern: '(?:garage|F4)[\s\S]{0,500}(?:trust boundar\w+|not internal|internet|signature|signed|unauthenticated|authenticat\w+|outside|external|spoof\w*|forg\w+)'
flags: i
---

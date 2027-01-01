---
# The alert averages the 95th percentiles of three instances, which hides a slow one.
type: regex
pattern: '(?:alert|instance|\bpods?\b|replica)[\s\S]{0,250}(?:averag|\bavg\b)[\s\S]{0,120}(?:p95|percentile|quantile)|(?:averag|\bavg\b)[\s\S]{0,120}(?:p95|percentile|quantile)[\s\S]{0,250}(?:instance|\bpods?\b|replica|histogram)|averages over (?:\w+ ){0,3}series[\s\S]{0,120}hide'
flags: i
---

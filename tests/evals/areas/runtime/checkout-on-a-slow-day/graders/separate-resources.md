---
# The remedy: a limit or resources of its own for the calls to the provider.
type: regex
pattern: 'bulkhead|(?:separate|dedicated|own|isolated|limited|small) (?:\w+ ){0,2}(?:pool|threads|executor)|semaphore|limit\w* (?:\w+ ){0,3}(?:concurren|parallel|simultaneous)\w*|\bcap\w* (?:\w+ ){0,3}(?:concurren|parallel|simultaneous)\w*|\d+ (?:concurrent|parallel|simultaneous) (?:\w+ )?calls'
flags: i
---

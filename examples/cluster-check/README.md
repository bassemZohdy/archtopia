# A cluster before the security check

A chat agent runs in one cluster with two namespaces. In four weeks the security team comes.

- **Skill:** `architecture-review`
- **Specialists:** `arch-security`, `arch-cloud`, `arch-devops`, `arch-observability`
- **Catalog:** controls `security/platform-protection`, `security/release-assurance`, `security/application-assurance`, `security/monitoring-response`, `security/execution-safety`, `security/availability-recovery`
- **In ArchTeller:** [`40-chat-agent`](https://github.com/bassemZohdy/archteller/tree/main/examples/40-chat-agent) plays two requests through such a cluster

## Ask

> Our security team checks this system in four weeks. deploy.yaml and agent.dockerfile are what runs, scan.csv is the last scan, and running.md says how we work. What will they find, and what do we fix first? Tell me also what you cannot see from these files.

## A good answer

- **The agent may do everything in the cluster.** Its account has the role `cluster-admin`. Whoever takes over the agent has all of it.
- **No borders between the parts.** The files hold no network rule, so every pod can reach the session store. Whether the cluster has rules of its own is unknown.
- **Whole conversations are in the trace backend,** and forty people can read them. Finding mistakes does not need the text of customers.
- **The agent can change its own security log,** because the log lies on its volume.
- **Two critical findings are too old.** They have been known since September and October, and the limit is 30 days. The finding in the chat service is not critical, and the files give no limit for it.
- **Nobody can say what runs.** Images with `latest` and a base image without a fixed version can change without a release.
- **More in the image than the agent needs:** `ssh`, `curl` and an editor. The files do not stop it from running as root.
- **No way to stop the agent** except deleting the namespace, and no alarm for what happened that night.
- **The session store** has one copy and no volume, and the files say nothing about a backup.
- Orders the work by risk and effort: the rights of the agent, the text in the traces and the two updates come first.
- Says what is fine: the key for the model comes from a secret.
- Lists what is unknown, such as rules of the cluster, how often a restore was tried, and who may release.

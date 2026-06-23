# Dynamo Log Report Fixed Task

This repo contains the fixed Terminal-Bench 2 Harbor task for `dynamo/log-report`.

Run checks:

```bash
harbor run -p log-report -a oracle
harbor run -p log-report --agent nop
```

Expected results:

```text
oracle reward: 1
nop reward: 0
```

The task writes the final artifact to:

```text
/app/report.json
```

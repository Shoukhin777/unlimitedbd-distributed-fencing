# UnlimitedBD Distributed Fencing

Created and owned by Shoukhin.

Provide a persistent receiver-side epoch gate for a synthetic protected key-value resource, atomically rejecting stale epochs and conflicting owners.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use a new local database path. The synthetic example demonstrates the persisted workflow.

```sh
python tool.py example.json --db state.sqlite
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Local SQLite file, resource IDs, explicit grant operations carrying increasing epochs and owner IDs, and protected put operations carrying the same owner/epoch.

Output: Atomic accepted/rejected operations and current protected values.

Limitations: Single authoritative SQLite receiver demonstration. Grant authorization is external and assumed trusted. No quorum, cryptographic caller identity, distributed consensus, production process fencing or arbitrary commands. Do not deploy this CLI as a privileged service.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Fencing #DistributedSystems #Sqlite #Concurrency #Safety #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.

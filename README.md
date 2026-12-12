# UnlimitedBD Cross Platform Agent

Created and owned by Shoukhin.

Collect bounded read-only local CPU, memory and volume snapshots and append them to an operator-selected JSONL observation file.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run a one-shot local snapshot using the example. To append records, use python tool.py example.json --volume . --output observations.jsonl with a dedicated operator-selected file. The output contains only explicit symbolic labels and local resource measurements.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: A symbolic operator-selected agent ID, trusted local directory and finite sample count/interval; optional append-only local observation file.

Output: Timestamped local resource snapshots with CPU count, available physical memory where supported and volume capacity.

Limitations: No remote control, command execution, hostname, user IDs, network discovery, credential collection, background daemon or remote uploads. Linux and Windows physical memory support; other platforms may return unavailable. File rotation is operator-managed.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#SystemMonitoring #Windows #Linux #Telemetry #Agent #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.

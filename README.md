# open-crm

Track synthetic leads from intake to a follow-up list.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py` with Python 3.12 from a fresh working directory. Commands use shell-style quoting. Enter one per line.

`add ID | note ID "text" | stage ID contacted|closed | followup`

```text
add demo
note demo "Requested sample"
stage demo contacted
followup
show
backup
quit
```

Expected last application result before show — `["demo"]`. Restart in the same folder to reopen `open-crm.json`. Use `backup` to replace the previous snapshot, then `restore` to replace current state with that snapshot. Restore only trusted local files.

## Limitations

No messaging, synchronization or real customer information. One local writer. State and backup are plaintext. Keep private data and credentials out of both files.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

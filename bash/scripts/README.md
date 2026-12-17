# Bash scripts workspace

Put personal `.sh` files in this directory. The directory is mounted read/write
at `/workspace/bash/scripts` in the Bash container and is persisted on the host.
Files are never executed automatically; run a selected script explicitly with
`make bash-run SCRIPT=name.sh`.

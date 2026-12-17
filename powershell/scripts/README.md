# PowerShell scripts workspace

Put personal `.ps1` files in this directory. The directory is mounted read/write
at `/workspace/powershell/scripts` in the PowerShell container and is persisted
on the host. Files are never executed automatically; run a selected script
explicitly with `make powershell-run SCRIPT=name.ps1`.

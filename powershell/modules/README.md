# PowerShell modules

Install personal modules into the persistent home using
`Install-PSResource -Name ModuleName -Scope CurrentUser`, or place module folders
here. `/workspace/powershell/modules` is added to `PSModulePath` and persists in
the repository. Avoid committing downloaded or generated module contents.

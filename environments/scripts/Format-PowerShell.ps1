$repositoryRoot = Resolve-Path (Join-Path $PSScriptRoot '../..')

Get-ChildItem -Path $repositoryRoot -Filter '*.ps1' -File -Recurse |
    ForEach-Object {
        $formatted = Invoke-Formatter -ScriptDefinition ([IO.File]::ReadAllText($_.FullName))
        [IO.File]::WriteAllText($_.FullName, $formatted)
    }

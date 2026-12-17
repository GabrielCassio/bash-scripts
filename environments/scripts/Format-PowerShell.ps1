$scriptRoots = @('/workspace/powershell/scripts', '/workspace/powershell/tests')

foreach ($scriptRoot in $scriptRoots) {
    Get-ChildItem -Path $scriptRoot -Filter '*.ps1' -File -Recurse |
        ForEach-Object {
            $formatted = Invoke-Formatter -ScriptDefinition ([IO.File]::ReadAllText($_.FullName))
            [IO.File]::WriteAllText($_.FullName, $formatted)
        }
}

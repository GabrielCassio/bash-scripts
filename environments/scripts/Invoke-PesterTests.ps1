$testFiles = @(Get-ChildItem -Path /workspace/powershell/tests -Filter '*.Tests.ps1' -File -Recurse -ErrorAction SilentlyContinue)

if ($testFiles.Count -eq 0) {
    Write-Host 'No Pester tests found; skipping.'
    exit 0
}

$result = Invoke-Pester -Path $testFiles.FullName -CI -PassThru
if ($result.FailedCount -gt 0 -or $result.Result -ne 'Passed') {
    exit 1
}

Describe 'PowerShell sandbox toolchain' {
    It 'runs on PowerShell 7 or newer' {
        $PSVersionTable.PSVersion.Major | Should -BeGreaterOrEqual 7
    }

    It 'has Pester installed' {
        Get-Module -Name Pester -ListAvailable | Should -Not -BeNullOrEmpty
    }

    It 'has PSScriptAnalyzer installed' {
        Get-Module -Name PSScriptAnalyzer -ListAvailable | Should -Not -BeNullOrEmpty
    }

    It 'runs as a non-root user with persistent workspaces' {
        [Environment]::UserName | Should -Not -Be 'root'
        Test-Path /workspace/powershell/scripts | Should -BeTrue
        Test-Path /lab-data | Should -BeTrue
    }
}

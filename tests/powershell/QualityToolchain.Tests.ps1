Describe 'PowerShell quality toolchain' {
    It 'runs on PowerShell 7 or newer' {
        $PSVersionTable.PSVersion.Major | Should -BeGreaterOrEqual 7
    }

    It 'has Pester installed' {
        Get-Module -Name Pester -ListAvailable | Should -Not -BeNullOrEmpty
    }

    It 'has PSScriptAnalyzer installed' {
        Get-Module -Name PSScriptAnalyzer -ListAvailable | Should -Not -BeNullOrEmpty
    }
}

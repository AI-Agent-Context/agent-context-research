[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$notebookTokenLines = @()
$notebookAccessToken = $null
$gcloudExitCode = $null

try {
    $notebookTokenLines = @(& gcloud auth application-default print-access-token)
    $gcloudExitCode = $LASTEXITCODE

    if ($gcloudExitCode -ne 0) {
        throw "gcloud auth application-default print-access-token exited with code $gcloudExitCode."
    }

    if ($notebookTokenLines.Count -ne 1) {
        throw 'gcloud did not return exactly one access-token line; nothing was copied.'
    }

    $notebookAccessToken = ([string]$notebookTokenLines[0]).Trim()
    if ([string]::IsNullOrWhiteSpace($notebookAccessToken) -or $notebookAccessToken -match '\s') {
        throw 'gcloud returned an empty or malformed access token; nothing was copied.'
    }

    Set-Clipboard -Value ('Bearer ' + $notebookAccessToken)
    Write-Host 'Copied a fresh Bearer token to the clipboard. Paste it into Orca''s Authorization header value.'
    Write-Host 'Clear the clipboard after pasting; Windows clipboard history may retain the token.'
}
catch {
    Write-Error -Message $_.Exception.Message
    exit 1
}
finally {
    $notebookTokenLines = $null
    $notebookAccessToken = $null
    $gcloudExitCode = $null
}

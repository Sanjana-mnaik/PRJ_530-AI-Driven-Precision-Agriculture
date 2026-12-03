param (
    [string]$PdfPath = "c:\PRJ-530\p\test_current.pdf",
    [string]$OutputDir = "c:\PRJ-530\p\pdf_pages"
)

Add-Type -AssemblyName System.Drawing
[Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null

if (-not (Test-Path $OutputDir)) {
    New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
}

Add-Type -AssemblyName System.Runtime.WindowsRuntime
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
Function Await($asyncOp, $type) {
    $asTask = $asTaskGeneric.MakeGenericMethod($type)
    $netTask = $asTask.Invoke($null, @($asyncOp))
    $netTask.Wait(-1) | Out-Null
    return $netTask.Result
}

$fileOp = [Windows.Storage.StorageFile]::GetFileFromPathAsync((Resolve-Path $PdfPath).Path)
$file = Await $fileOp ([Windows.Storage.StorageFile])

$docOp = [Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)
$pdfDoc = Await $docOp ([Windows.Data.Pdf.PdfDocument])
Write-Host "Total PDF pages: $($pdfDoc.PageCount)"

for ($i = 0; $i -lt $pdfDoc.PageCount; $i++) {
    $page = $pdfDoc.GetPage($i)
    $renderOptions = [Windows.Data.Pdf.PdfPageRenderOptions]::new()
    $renderOptions.DestinationWidth = [uint32]1800
    
    $pngFile = Join-Path $OutputDir ("page_$($i+1).png")
    $tempItem = New-Item -ItemType File -Force -Path $pngFile
    $outFileOp = [Windows.Storage.StorageFile]::GetFileFromPathAsync($tempItem.FullName)
    $outFile = Await $outFileOp ([Windows.Storage.StorageFile])
    
    $streamOp = $outFile.OpenAsync([Windows.Storage.FileAccessMode]::ReadWrite)
    $stream = Await $streamOp ([Windows.Storage.Streams.IRandomAccessStream])
    
    $asTaskAction = ([System.WindowsRuntimeSystemExtensions].GetMethods() | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction' })[0]
    $renderOp = $page.RenderToStreamAsync($stream, $renderOptions)
    $renderTask = $asTaskAction.Invoke($null, @($renderOp))
    $renderTask.Wait(-1) | Out-Null
    
    $flushOp = $stream.FlushAsync()
    $flushTask = $asTaskGeneric.MakeGenericMethod([bool]).Invoke($null, @($flushOp))
    $flushTask.Wait(-1) | Out-Null
    $stream.Dispose()
    Write-Host "Rendered page $($i+1) to $pngFile"
}

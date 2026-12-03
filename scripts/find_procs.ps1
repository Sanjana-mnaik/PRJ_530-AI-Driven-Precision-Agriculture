Get-Process | Where-Object { $_.ProcessName -match "word|office|wps" } | Select-Object Id, ProcessName, MainWindowTitle

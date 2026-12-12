<#
.SYNOPSIS
    Configura el Programador de tareas de Windows para ejecutar run_weekly.py automáticamente cada semana.

.DESCRIPTION
    Crea una tarea programada que ejecuta el generador semanal de episodios DSTRADE.
    Por defecto se ejecuta los domingos a las 10:00 AM.

.NOTES
    Requiere ejecución como Administrador para crear la tarea.
    El script configura:
    - Trigger semanal (domingos 10:00)
    - Ejecución con python.exe del entorno actual
    - Directorio de trabajo: X:\DSTRADE
    - Logs en _scripts\run_weekly_YYYY-WNN.log

.EXAMPLE
    # Ejecutar como Administrador:
    powershell -ExecutionPolicy Bypass -File _scripts\setup_weekly_scheduler.ps1

.EXAMPLE
    # Personalizar día/hora:
    powershell -ExecutionPolicy Bypass -File _scripts\setup_weekly_scheduler.ps1 -Day Sunday -Hour 10 -Minute 0
#>

param(
    [Parameter(Mandatory=$false)]
    [ValidateSet('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')]
    [string]$Day = 'Sunday',
    
    [Parameter(Mandatory=$false)]
    [ValidateRange(0,23)]
    [int]$Hour = 10,
    
    [Parameter(Mandatory=$false)]
    [ValidateRange(0,59)]
    [int]$Minute = 0,
    
    [Parameter(Mandatory=$false)]
    [string]$TaskName = 'DSTRADE_Weekly_Episodes',
    
    [Parameter(Mandatory=$false)]
    [string]$Description = 'Genera automáticamente 2 episodios educativos de YouTube sobre Order Flow cada semana',
    
    [Parameter(Mandatory=$false)]
    [Switch]$Force
)

# Verificar permisos de administrador
$principal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Error "Este script requiere permisos de Administrador."
    Write-Host "Ejecuta PowerShell como Administrador y vuelve a intentarlo." -ForegroundColor Yellow
    exit 1
}

# Rutas
$ProjectRoot = "X:\DSTRADE"
$ScriptPath = "$ProjectRoot\_scripts\run_weekly.py"
$PythonExe = (Get-Command python).Source
$WorkingDir = $ProjectRoot
$LogDir = "$ProjectRoot\_scripts"

# Verificar que existe el script
if (-not (Test-Path $ScriptPath)) {
    Write-Error "No se encuentra run_weekly.py en $ScriptPath"
    exit 1
}

Write-Host "Configurando tarea programada: $TaskName" -ForegroundColor Cyan
Write-Host "  Python: $PythonExe" -ForegroundColor Gray
Write-Host "  Script: $ScriptPath" -ForegroundColor Gray
Write-Host "  Directorio: $WorkingDir" -ForegroundColor Gray
Write-Host "  Trigger: $Day a las $Hour:`"{$Minute:D2}"" -ForegroundColor Gray

# Verificar si ya existe la tarea
$existingTask = Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue
if ($existingTask) {
    if ($Force) {
        Write-Host "La tarea ya existe. Eliminando versión anterior..." -ForegroundColor Yellow
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    } else {
        Write-Error "La tarea '$TaskName' ya existe. Usa -Force para sobrescribir."
        exit 1
    }
}

# Crear acción: ejecutar python run_weekly.py
$action = New-ScheduledTaskAction `
    -Execute $PythonExe `
    -Argument "$ScriptPath" `
    -WorkingDirectory $WorkingDir

# Crear trigger semanal
$trigger = New-ScheduledTaskTrigger `
    -Weekly `
    -DaysOfWeek $Day `
    -At "$Hour:`"{$Minute:D2}"`

# Configuración de la tarea
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable `
    -ExecutionTimeLimit (New-TimeSpan -Hours 4) `
    -MultipleInstances IgnoreNew

# Principal: ejecutar con el usuario actual (no requiere contraseña)
$principal = New-ScheduledTaskPrincipal `
    -UserId (whoami) `
    -LogonType Interactive `
    -RunLevel Highest

# Registrar la tarea
Register-ScheduledTask `
    -TaskName $TaskName `
    -Description $Description `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Force

Write-Host "`n[TASK CREADA] $TaskName" -ForegroundColor Green
Write-Host "  Próxima ejecución: $(Get-ScheduledTask -TaskName $TaskName | Select-Object -ExpandProperty Triggers | Select-Object -ExpandProperty NextRunTime)" -ForegroundColor Gray

# Mostrar información de la tarea
Write-Host "`nPara verificar:" -ForegroundColor Cyan
Write-Host "  Get-ScheduledTask -TaskName '$TaskName'" -ForegroundColor Gray
Write-Host "`nPara ejecutar manualmente:" -ForegroundColor Cyan
Write-Host "  Start-ScheduledTask -TaskName '$TaskName'" -ForegroundColor Gray
Write-Host "`nPara ver logs:" -ForegroundColor Cyan
Write-Host "  Get-EventLog -LogName Application -Source 'TaskScheduler' | Where-Object { `$_.Message -like '*$TaskName*' }" -ForegroundColor Gray
Write-Host "`nLogs del script en: $LogDir\run_weekly_YYYY-WNN.log" -ForegroundColor Gray

# Opcional: crear también un acceso directo en Inicio para el bridge de Telegram (si no existe)
$StartupPath = [Environment]::GetFolderPath('Startup')
$BridgeShortcut = "$StartupPath\DSTRADE Telegram Bridge.lnk"
if (-not (Test-Path $BridgeShortcut)) {
    Write-Host "`n[NOTA] El bridge de Telegram no está configurado para auto-arranque." -ForegroundColor Yellow
    Write-Host "Ejecuta: powershell -ExecutionPolicy Bypass -File _scripts\crear_acceso_inicio.ps1" -ForegroundColor Gray
}

Write-Host "`n¡Configuración completada!" -ForegroundColor Green
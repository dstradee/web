<#
.SYNOPSIS
    Crea un acceso directo al bridge de Telegram en la carpeta de inicio de Windows
    para que se ejecute automaticamente al encender el portatil.

.DESCRIPTION
    Crea un acceso directo (.lnk) en shell:startup que apunta a iniciar_bridge.vbs
    usando pythonw.exe para ejecutarse sin ventana de consola visible.
#>

# Ruta al script VBS
$vbsPath = "X:\DSTRADE\_scripts\iniciar_bridge.vbs"

# Carpeta de inicio de Windows (shell:startup)
$startupFolder = [Environment]::GetFolderPath("Startup")

# Nombre del acceso directo
$shortcutName = "DSTRADE Telegram Bridge.lnk"
$shortcutPath = Join-Path $startupFolder $shortcutName

# Verificar que el VBS existe
if (-not (Test-Path $vbsPath)) {
    Write-Error "No se encuentra el script VBS en: $vbsPath"
    exit 1
}

# Crear el objeto Shell para crear el acceso directo
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)

# Configurar el acceso directo
$shortcut.TargetPath = "wscript.exe"
$shortcut.Arguments = "`"$vbsPath`""
$shortcut.WorkingDirectory = (Split-Path $vbsPath -Parent)
$shortcut.Description = "Inicia el bridge de Telegram para DSTRADE automaticamente al iniciar Windows"
$shortcut.IconLocation = "C:\Windows\System32\wscript.exe, 0"
$shortcut.Save()

Write-Host "OK Acceso directo creado en: $shortcutPath"
Write-Host "Carpeta de inicio: $startupFolder"
Write-Host "Apunta a: $vbsPath"

# Verificar que se creo
if (Test-Path $shortcutPath) {
    Write-Host "OK Verificacion: Acceso directo creado correctamente"
} else {
    Write-Error "No se pudo crear el acceso directo"
}
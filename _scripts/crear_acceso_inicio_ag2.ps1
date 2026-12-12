#Crea un acceso directo AG2 para el bridge de Telegram en la carpeta de inicio de Windows
#para que se ejecute automáticamente al iniciar Windows.
#
#Ruta: X:\DSTRADE\_scripts\iniciar_ag2.vbs
#
#Asunto: Inicializador AG2 silencioso

# Ruta al script VBS
$vbsPath = "X:\DSTRADE\_scripts\iniciar_ag2.vbs"

# Carpeta de inicio de Windows (shell:startup)
$startupFolder = [Environment]::GetFolderPath("Startup")

# Nombre del acceso directo
$shortcutName = "DSTRADE AG2 Bridge.lnk"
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
$shortcut.Description = "Inicia el bridge AG2 de Telegram para DSTRADE automáticamente al iniciar Windows"
$shortcut.IconLocation = "C:\Windows\System32\wscript.exe, 0"
$shortcut.Save()

Write-Host "OK Acceso directo creado en: $shortcutPath"
Write-Host "Carpeta de inicio: $startupFolder"
Write-Host "Apunta a: $vbsPath"

# Verificar que se creó
if (Test-Path $shortcutPath) {
    Write-Host "OK Verificación: Acceso directo creado correctamente"
} else {
    Write-Error "No se pudo crear el acceso directo"
}

# Instala Poppins (carpeta fuentes/) para el usuario actual, sin permisos de administrador.
# Copia los .ttf a la carpeta de fuentes del usuario, los registra en HKCU y avisa a Windows,
# así LibreOffice los ve sin cerrar sesión. Uso:
#   powershell -NoProfile -ExecutionPolicy Bypass -File .\instalar_fuentes.ps1

$origen  = Join-Path $PSScriptRoot "fuentes"
$destino = Join-Path $env:LOCALAPPDATA "Microsoft\Windows\Fonts"
$clave   = "HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts"

New-Item -ItemType Directory -Force -Path $destino | Out-Null
if (-not (Test-Path $clave)) { New-Item -Path $clave -Force | Out-Null }

Add-Type -Namespace Fuentes -Name Gdi -MemberDefinition @'
[DllImport("gdi32.dll", CharSet = CharSet.Unicode)] public static extern int AddFontResource(string archivo);
[DllImport("user32.dll", CharSet = CharSet.Unicode)] public static extern System.IntPtr SendMessageTimeout(
    System.IntPtr hWnd, uint msg, System.IntPtr wParam, System.IntPtr lParam, uint flags, uint timeout, out System.IntPtr result);
'@

foreach ($ttf in Get-ChildItem $origen -Filter "Poppins-*.ttf") {
    $archivo = Join-Path $destino $ttf.Name
    Copy-Item $ttf.FullName $archivo -Force
    # "Poppins-SemiBold.ttf" -> "Poppins SemiBold (TrueType)"
    $nombre = ($ttf.BaseName -replace "-", " ") + " (TrueType)"
    New-ItemProperty -Path $clave -Name $nombre -Value $archivo -PropertyType String -Force | Out-Null
    [void][Fuentes.Gdi]::AddFontResource($archivo)
    Write-Host "Instalada: $nombre"
}

# WM_FONTCHANGE a todas las ventanas
$r = [System.IntPtr]::Zero
[void][Fuentes.Gdi]::SendMessageTimeout([System.IntPtr]0xffff, 0x001D, [System.IntPtr]::Zero, [System.IntPtr]::Zero, 2, 1000, [ref]$r)
Write-Host "Listo. Si LibreOffice estaba abierto, cerrarlo antes de generar."

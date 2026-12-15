Unicode true
!define APPNAME "VERO"
!define APPVER "3.0.0"

VIProductVersion "3.0.0.0"
VIAddVersionKey /LANG=2052 "ProductName" "VERO"
VIAddVersionKey /LANG=2052 "FileDescription" "VERO"
VIAddVersionKey /LANG=2052 "CompanyName" "吟年"
VIAddVersionKey /LANG=2052 "LegalCopyright" "Copyright © 2026 吟年. All rights reserved."
VIAddVersionKey /LANG=2052 "FileVersion" "3.0.0"
VIAddVersionKey /LANG=2052 "ProductVersion" "3.0.0"
VIAddVersionKey /LANG=2052 "OriginalFilename" "VERO.exe"
VIAddVersionKey /LANG=2052 "InternalName" "VERO"

Name "${APPNAME}"
OutFile "..\out\VERO_3.0.exe"
InstallDir "$LOCALAPPDATA\Programs\VERO"
InstallDirRegKey HKCU "Software\VERO" "InstallDir"
RequestExecutionLevel user
SetCompressor /SOLID lzma
SetCompressorDictSize 64

Icon "..\app\assets\vero.ico"
UninstallIcon "..\app\assets\vero.ico"

Page directory
Page instfiles
UninstPage uninstConfirm
UninstPage instfiles

Section "安装 ${APPNAME}"
  SetOutPath "$INSTDIR"
  File /r "..\dist\VERO\*.*"
  CreateShortcut "$DESKTOP\${APPNAME}.lnk" "$INSTDIR\VERO.exe" "" "$INSTDIR\VERO.exe" 0
  CreateDirectory "$SMPROGRAMS\${APPNAME}"
  CreateShortcut "$SMPROGRAMS\${APPNAME}\${APPNAME}.lnk" "$INSTDIR\VERO.exe" "" "$INSTDIR\VERO.exe" 0
  CreateShortcut "$SMPROGRAMS\${APPNAME}\卸载 ${APPNAME}.lnk" "$INSTDIR\Uninstall.exe"
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\VERO" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "DisplayVersion" "${APPVER}"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "Publisher" "吟年"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "DisplayIcon" "$INSTDIR\VERO.exe"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO" "NoRepair" 1
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\${APPNAME}.lnk"
  RMDir /r "$SMPROGRAMS\${APPNAME}"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir /r "$INSTDIR"
  RMDir /r "$LOCALAPPDATA\VERO"
  DeleteRegKey HKCU "Software\VERO"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\VERO"
SectionEnd

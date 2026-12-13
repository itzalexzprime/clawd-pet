; Build with build.ps1, which creates dist\Clawd-Pet first.
#define AppName "Clawd-Pet"
#define OldName "Desktop Pet"
#define AppVersion "1.2.0"
#define AppExe "Clawd-Pet.exe"
#ifndef SourceDir
  #define SourceDir "..\dist\Clawd-Pet"
#endif

[Setup]
AppId={{7B1E4C52-9D3A-4F0E-8C6B-2A5D1F9E3B74}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppName}
DefaultDirName={autopf}\{#AppName}
; An upgrade from the old name moves to the new folder.
UsePreviousAppDir=no
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
AppMutex=DesktopPetSingleInstance
SetupIconFile=pet.ico
UninstallDisplayIcon={app}\{#AppExe}
OutputDir=..\release
OutputBaseFilename=Clawd-Pet-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Add a desktop icon"
Name: "startup"; Description: "Start the pet when Windows starts"; Flags: unchecked

[InstallDelete]
; What versions up to 1.1.0 left behind under the old name.
Type: files; Name: "{autoprograms}\{#OldName}.lnk"
Type: files; Name: "{autodesktop}\{#OldName}.lnk"
Type: files; Name: "{userstartup}\{#OldName}.lnk"
Type: files; Name: "{autopf}\{#OldName}\DesktopPet.exe"
Type: files; Name: "{autopf}\{#OldName}\unins000.exe"
Type: files; Name: "{autopf}\{#OldName}\unins000.dat"
Type: filesandordirs; Name: "{autopf}\{#OldName}\_internal"
Type: dirifempty; Name: "{autopf}\{#OldName}"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon
Name: "{userstartup}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: startup

[Run]
Filename: "{app}\{#AppExe}"; Description: "Start {#AppName} now"; Flags: nowait postinstall skipifsilent

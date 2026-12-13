; Build with build.ps1, which creates dist\DesktopPet first.
#define AppName "Desktop Pet"
#define AppVersion "1.1.0"
#define AppExe "DesktopPet.exe"
#ifndef SourceDir
  #define SourceDir "..\dist\DesktopPet"
#endif

[Setup]
AppId={{7B1E4C52-9D3A-4F0E-8C6B-2A5D1F9E3B74}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Desktop Pet
DefaultDirName={autopf}\{#AppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
AppMutex=DesktopPetSingleInstance
SetupIconFile=pet.ico
UninstallDisplayIcon={app}\{#AppExe}
OutputDir=..\release
OutputBaseFilename=DesktopPet-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Add a desktop icon"
Name: "startup"; Description: "Start the pet when Windows starts"; Flags: unchecked

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon
Name: "{userstartup}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: startup

[Run]
Filename: "{app}\{#AppExe}"; Description: "Start {#AppName} now"; Flags: nowait postinstall skipifsilent

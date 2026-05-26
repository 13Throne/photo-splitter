[Setup]
AppName=Photo Splitter
AppVersion=1.0
AppPublisher=Photo Splitter
DefaultDirName={autopf}\Photo Splitter
DefaultGroupName=Photo Splitter
OutputDir=Output
OutputBaseFilename=PhotoSplitter_Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern
SetupIconFile=app_icon.ico

[Files]
Source: "dist\Photo Splitter.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Photo Splitter"; Filename: "{app}\Photo Splitter.exe"
Name: "{commondesktop}\Photo Splitter"; Filename: "{app}\Photo Splitter.exe"

[Run]
Filename: "{app}\Photo Splitter.exe"; Description: "Launch Photo Splitter"; Flags: nowait postinstall skipifsilent
[Setup]
AppName=PyPas$
AppVersion=1.0
DefaultDirName={pf}\GeradorSenhas
DefaultGroupName=Gerador de Senhas
OutputDir=instalador
OutputBaseFilename=GeradorSenhas_Setup

[Files]
Source: "dist\GeradorSenhas.exe"; DestDir: "{app}"

[Icons]
Name: "{group}\Gerador de Senhas"; Filename: "{app}\GeradorSenhas.exe"
Name: "{userdesktop}\Gerador de Senhas"; Filename: "{app}\GeradorSenhas.exe"
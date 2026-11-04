Set sh = CreateObject("WScript.Shell")
root = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
pyw = root & "\.venv\Scripts\pythonw.exe"
keeper = root & "\genzpilots\keep_genz_pilots.py"
sh.Run """" & pyw & """ """ & keeper & """", 0, False

@echo off
cd /d "%~dp0"
if not exist Temp mkdir Temp
set TMP=%~dp0Temp
set TEMP=%TMP%
call "..\UE_5.7\Engine\Build\BatchFiles\Build.bat" JNUverseEditor Win64 Development -Project="%~dp0JNUverse.uproject" -WaitMutex -NoHotReloadFromIDE -NoUBA -MaxParallelActions=4

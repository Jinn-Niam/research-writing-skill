@echo off
setlocal enabledelayedexpansion

REM SessionStart hook for the NIW Research Writing Assistant plugin (Windows).
REM Usage: run-hook.cmd session-start

set "SCRIPT_DIR=%~dp0"
set "PLUGIN_ROOT=%SCRIPT_DIR%.."

if "%1"=="session-start" (
    REM Read the skill file content.
    set "SKILL_FILE=%PLUGIN_ROOT%\skills\using-research-writing\SKILL.md"
    
    if exist "!SKILL_FILE!" (
        REM For Windows, output a simplified JSON response.
        echo {"additional_context": "The NIW Research Writing Assistant is loaded. For NIW or research writing tasks, call the research-writing:using-research-writing skill."}
    ) else (
        echo {"additional_context": "The NIW Research Writing Assistant is loaded, but the entry skill file was not found."}
    )
) else (
    echo {"error": "Unknown hook: %1"}
)

endlocal

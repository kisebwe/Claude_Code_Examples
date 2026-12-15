import os
import subprocess
import sys

sound_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sounds', 'notification.mp3')

# Playback volume: 0.0 (silent) to 1.0 (full). Lower it if the sound is too loud.
VOLUME = 0.10

try:
    if sys.platform == 'darwin':
        # macOS: built-in command-line audio player
        subprocess.run(['afplay', '-v', str(VOLUME), sound_path], timeout=4)
    elif sys.platform == 'win32':
        # Windows: play through PowerShell without opening a media player window
        ps_command = f'''
        Add-Type -AssemblyName presentationCore
        $mediaPlayer = New-Object System.Windows.Media.MediaPlayer
        $mediaPlayer.Open([uri]::new("{sound_path}"))
        $mediaPlayer.Volume = {VOLUME}
        $mediaPlayer.Play()
        Start-Sleep -Milliseconds 1500
        $mediaPlayer.Close()
        '''
        subprocess.run(['powershell', '-WindowStyle', 'Hidden', '-Command', ps_command],
                       creationflags=subprocess.CREATE_NO_WINDOW, timeout=4)
except Exception:
    # Never let a sound problem break Claude Code
    pass

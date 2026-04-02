import tkinter as tk
import random
import threading
import subprocess
import sys
import os
import tempfile

# ─── CONFIG ───────────────────────────────────────────────────────────────────
AUTHOR_NAME = "Dreamthe2nd"
GAME_TITLE  = "Pixelled Adventure"
GAME_SUB    = "Open World RPG — Early Access"
# ──────────────────────────────────────────────────────────────────────────────

# Real QR code matrix for https://sites.google.com/dpshyderabad.com/april-fools/home
QR_MATRIX = [[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,0,1,0,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,0,0],[0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,1,1,1,0,1,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0],[0,0,1,0,1,1,1,0,1,0,1,0,1,1,0,1,0,1,0,0,0,1,1,1,0,1,1,0,1,0,1,1,1,0,1,0,0],[0,0,1,0,1,1,1,0,1,0,1,1,1,1,0,0,1,0,1,1,1,1,1,0,1,0,0,0,1,0,1,1,1,0,1,0,0],[0,0,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1,0,0,1,1,1,0,0,1,0,0,1,0,1,1,1,0,1,0,0],[0,0,1,0,0,0,0,0,1,0,1,0,0,1,0,0,0,1,1,1,1,0,0,0,1,0,1,0,1,0,0,0,0,0,1,0,0],[0,0,1,1,1,1,1,1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,1,1,1,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,1,1,0,0,0,0,1,1,0,0,1,0,0,0,0,0,0,0,0,0,0],[0,0,1,0,1,1,1,1,1,0,0,0,0,0,0,1,1,1,0,1,0,1,0,0,1,0,0,0,1,1,1,1,1,0,0,0,0],[0,0,0,0,1,1,0,1,0,0,0,0,0,1,1,0,0,0,1,1,1,1,0,0,0,1,0,0,1,1,0,1,1,0,1,0,0],[0,0,1,0,1,0,1,1,1,0,0,1,1,0,1,0,0,1,1,1,0,0,1,1,0,0,0,0,0,0,1,0,1,1,0,0,0],[0,0,1,0,1,0,1,1,0,1,0,0,1,0,0,0,1,0,0,0,0,0,1,1,1,0,0,1,1,0,1,1,1,0,1,0,0],[0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,1,0,1,0,0,0,0,1,0,0,1,0,1,1,1,0,0,0,0,0],[0,0,0,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0,1,0,0,0,1,1,1,0,0],[0,0,0,1,0,0,0,1,1,1,0,1,1,0,0,1,0,0,0,1,0,0,1,0,1,0,0,1,1,1,1,1,1,1,0,0,0],[0,0,0,0,1,0,0,0,0,1,1,1,1,1,0,0,0,0,1,0,0,1,1,1,1,0,1,1,1,0,1,1,1,0,0,0,0],[0,0,1,0,1,0,0,0,1,0,1,0,0,1,1,1,0,0,1,1,0,1,0,0,1,0,1,1,0,1,1,0,0,0,1,0,0],[0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,1,0,1,1,1,1,1,0,0,1,0,1,1,1,0,1,1,1,1,0,0],[0,0,1,1,1,1,1,1,1,1,0,1,1,1,0,1,1,1,0,0,1,0,0,1,1,0,1,1,1,1,1,0,1,1,0,0,0],[0,0,1,1,0,1,0,0,0,0,1,0,0,0,0,1,1,1,0,0,1,0,1,1,0,0,0,1,1,1,1,1,1,1,0,0,0],[0,0,1,0,1,1,0,0,1,0,1,1,1,0,0,0,1,1,0,1,0,1,0,0,0,0,1,1,0,1,1,1,0,1,0,0,0],[0,0,1,1,0,0,1,0,0,0,1,0,0,1,0,1,0,1,0,1,1,1,1,0,0,1,0,0,1,1,0,0,1,0,1,0,0],[0,0,1,0,1,1,0,1,1,1,1,1,0,1,1,1,0,1,1,0,0,0,1,0,1,0,0,0,0,1,0,0,0,1,0,0,0],[0,0,1,0,0,0,1,1,0,0,1,0,1,1,1,1,0,1,1,0,0,1,1,1,1,1,0,1,1,0,0,1,1,0,1,0,0],[0,0,1,0,1,0,0,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,0,0,1,1,1,1,1,1,1,0,0,0,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,1,1,0,1,1,1,1,1,0,0,1,1,0,0,0,1,0,1,0,1,0,0],[0,0,1,1,1,1,1,1,1,0,0,1,1,0,1,0,1,1,0,1,0,0,1,1,1,1,1,0,1,0,1,0,1,1,0,0,0],[0,0,1,0,0,0,0,0,1,0,1,0,1,1,1,0,1,1,1,0,0,1,1,1,1,1,1,0,0,0,1,1,1,0,0,0,0],[0,0,1,0,1,1,1,0,1,0,1,1,1,1,1,1,1,1,0,1,0,0,0,0,1,0,1,1,1,1,1,1,0,1,0,0,0],[0,0,1,0,1,1,1,0,1,0,1,1,0,0,1,0,0,0,1,1,1,1,1,0,0,1,1,1,0,0,1,0,1,1,1,0,0],[0,0,1,0,1,1,1,0,1,0,1,0,1,1,1,0,1,1,1,1,0,0,0,0,1,0,0,0,1,1,0,1,1,0,0,0,0],[0,0,1,0,0,0,0,0,1,0,0,1,1,1,1,0,0,1,1,0,0,1,1,1,1,0,0,1,1,0,1,1,1,0,0,0,0],[0,0,1,1,1,1,1,1,1,0,1,1,1,0,1,1,0,0,0,1,0,0,0,0,1,0,1,1,0,1,0,0,0,1,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]

# No winotify — use PowerShell WinRT toasts directly (works on all Win10/11)

root = tk.Tk()
root.title(f"{GAME_TITLE} Launcher")
root.configure(bg='black')
root.resizable(False, False)
root.attributes('-fullscreen', True)   # fullscreen for loading/scan/chaos
root.attributes('-topmost', True)

W = root.winfo_screenwidth()
H = root.winfo_screenheight()

# phase: 0=loading 1=scanning 2=transition 3=chaos 4=powershell 5=bsod 6=reveal
phase = 0

canvas = tk.Canvas(root, width=W, height=H, bg='black', highlightthickness=0)
canvas.pack(fill='both', expand=True)

# ─── TOAST NOTIFICATIONS (pure PowerShell WinRT — no winotify needed) ─────────
toast_data = [
    ("Startup error",     "Failed to verify publisher certificate. Proceeding anyway..."),
    ("Security warning",  "Windows Defender flagged pixelled_core.exe. Attempting to bypass..."),
    ("Connection error",  "Server handshake failed. Retrying with unencrypted channel."),
    ("Critical error",    "Memory allocation fault in world_generator.dll — attempting recovery"),
    ("Launcher unstable", "3 system conflicts detected. Game may not run correctly."),
    ("ERROR 0x80070005",  "Access denied — PixelledAdventure_core.exe could not be loaded."),
]

def fire_toast(title, msg):
    # Method 1: WinRT via PS1 file (most reliable, no app registration needed on Win11)
    ps = f"""$null = [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType=WindowsRuntime]
$null = [Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType=WindowsRuntime]
$xml = [Windows.Data.Xml.Dom.XmlDocument]::new()
$xml.LoadXml('<toast duration="long"><visual><binding template="ToastGeneric"><text>{GAME_TITLE}</text><text>{title} - {msg}</text></binding></visual></toast>')
$notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('{GAME_TITLE}')
$notifier.Show([Windows.UI.Notifications.ToastNotification]::new($xml))
Start-Sleep 2
"""
    try:
        tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.ps1', delete=False, encoding='utf-8')
        tmp.write(ps)
        tmp.close()
        subprocess.Popen(
            ['powershell', '-ExecutionPolicy', 'Bypass',
             '-WindowStyle', 'Hidden', '-File', tmp.name],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        threading.Timer(8, lambda: os.unlink(tmp.name) if os.path.exists(tmp.name) else None).start()
    except Exception:
        pass

def schedule_toasts():
    delays = [5000, 16000, 28000, 40000, 54000, 68000]
    for i, (title, msg) in enumerate(toast_data):
        root.after(delays[i], lambda t=title, m=msg: threading.Thread(
            target=fire_toast, args=(t, m), daemon=True).start())

# ─── MATRIX RAIN ──────────────────────────────────────────────────────────────
CELL   = 16
COLS_M = W // CELL + 1
drops  = [random.randint(-60, 0) for _ in range(COLS_M)]
CHARS  = "アイウエオカキクケコサシスセソタチツテトナニヌネノABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&"

def draw_matrix():
    canvas.delete('matrix')
    for i in range(COLS_M):
        drops[i] += 1
        x = i * CELL
        y = drops[i] * CELL
        canvas.create_text(x, y, text=random.choice(CHARS),
                           fill='#AAFFAA', font=('Courier', CELL-2, 'bold'),
                           anchor='nw', tags='matrix')
        trail_len = random.randint(6, 20)
        for t in range(1, trail_len):
            ty = y - t * CELL
            if ty < -CELL: break
            ratio = 1 - t / trail_len
            gv = max(18, int(200 * ratio))
            canvas.create_text(x, ty, text=random.choice(CHARS),
                               fill=f'#00{gv:02X}00',
                               font=('Courier', CELL-3),
                               anchor='nw', tags='matrix')
        if y > H and random.random() > 0.97:
            drops[i] = random.randint(-40, 0)
    canvas.tag_lower('matrix')

def matrix_loop():
    if phase == 3:
        draw_matrix()
        canvas.tag_raise('errors')
        root.after(65, matrix_loop)

# ─── LOADING PHASE (~60s) ─────────────────────────────────────────────────────
loading_steps = [
    (0,  "Initializing launcher..."),
    (4,  "Checking system requirements..."),
    (8,  "Verifying DirectX 12 compatibility..."),
    (12, "Loading game manifest..."),
    (16, "Fetching patch notes from server..."),
    (20, "Downloading world data (2.3 GB)..."),
    (26, "Extracting game assets..."),
    (31, "Loading creature database (1025 entries)..."),
    (36, "Generating open world seed..."),
    (41, "Compiling shaders (this may take a while)..."),
    (47, "Loading multiplayer modules..."),
    (52, "Connecting to Pixelled Adventure servers..."),
    (57, "Applying texture packs and mods..."),
    (63, "Spawning NPCs and wild encounters..."),
    (68, "Loading save data..."),
    (73, "Initializing physics engine..."),
    (78, "Building chunk cache..."),
    (83, "Loading audio engine..."),
    (88, "Preparing HUD and UI elements..."),
    (93, "Finalizing world generation..."),
    (97, "Ready to launch!"),
]

def show_loading():
    canvas.delete('all')
    for i in range(40):
        s = int(i * 3)
        canvas.create_rectangle(0, i*(H//40), W, (i+1)*(H//40),
                                 fill=f'#{s:02X}{s:02X}{min(255,s*2):02X}', outline='')
    canvas.create_text(W//2+3, H//2-183, text=GAME_TITLE,
                       fill='#003388', font=('Courier', 52, 'bold'), anchor='center')
    canvas.create_text(W//2,   H//2-185, text=GAME_TITLE,
                       fill='#44AAFF', font=('Courier', 52, 'bold'), anchor='center')
    canvas.create_text(W//2, H//2-120, text=GAME_SUB,
                       fill='#88CCFF', font=('Courier', 16), anchor='center')
    canvas.create_line(W//2-340, H//2-90, W//2+340, H//2-90, fill='#224466')
    canvas.create_text(W//2, H//2-60, text="Initializing launcher...",
                       fill='#AACCEE', font=('Courier', 13), anchor='center', tags='lstatus')
    canvas.create_rectangle(W//2-320, H//2-20, W//2+320, H//2+14,
                             outline='#224488', fill='#050D1A', width=2)
    canvas.create_rectangle(W//2-318, H//2-18, W//2-318, H//2+12,
                             fill='#1177FF', outline='', tags='lbar')
    canvas.create_text(W//2, H//2+36, text="0%", fill='#44AAFF',
                       font=('Courier', 11), anchor='center', tags='lpct')
    canvas.create_text(W//2, H//2+80,
                       text="v1.0.0-early-access  |  Build 2025.04.01  |  Windows x64",
                       fill='#334455', font=('Courier', 10), anchor='center')
    canvas.create_rectangle(0, H-52, W, H, fill='#1A0000', outline='')
    canvas.create_text(W//2, H-28,
                       text="⚠   WARNING: This software has NOT been verified with McAfee or Windows Defender — errors may occur   ⚠",
                       fill='#FF5500', font=('Courier', 11, 'bold'), anchor='center')

def animate_loading(step=0):
    if phase != 0: return
    bw = int(636 * step / 100)
    canvas.coords('lbar', W//2-318, H//2-18, W//2-318+bw, H//2+12)
    canvas.itemconfig('lpct', text=f"{step}%")
    for thr, msg in reversed(loading_steps):
        if step >= thr:
            canvas.itemconfig('lstatus', text=msg)
            break
    if step < 100:
        root.after(600, lambda: animate_loading(step + 1))
    else:
        root.after(800, start_scan_phase)

# ─── SCAN PHASE (~25s) ────────────────────────────────────────────────────────
scan_files = [
    "PixelledAdventure_core.exe",  "world_generator.dll",
    "creature_database.pak",       "audio_engine.dll",
    "shader_cache.bin",            "multiplayer_module.dll",
    "save_manager.exe",            "texture_pack_hd.pak",
    "physics_engine.dll",          "launcher_bootstrap.exe",
    "netcode_v2.dll",              "ui_renderer.dll",
    "chunk_loader.exe",            "npc_ai_module.dll",
    "weather_system.dll",          "PixelledAdventure_assets.pak",
]

def start_scan_phase():
    global phase
    phase = 1
    canvas.delete('all')
    canvas.create_rectangle(0, 0, W, H, fill='#0D0D0D', outline='')
    canvas.create_text(W//2, 60,
                       text="Performing pre-launch security scan...",
                       fill='#FFAA00', font=('Courier', 18, 'bold'), anchor='center')
    canvas.create_text(W//2, 100,
                       text="Please wait while files are verified",
                       fill='#666666', font=('Courier', 12), anchor='center')
    canvas.create_rectangle(W//2-400, 134, W//2+400, 158,
                             outline='#FFAA00', fill='#1A1100', width=2)
    canvas.create_rectangle(W//2-398, 136, W//2-398, 156,
                             fill='#FFAA00', outline='', tags='sbar')
    canvas.create_text(W//2, 172, text="Scanning: —",
                       fill='#AAAAAA', font=('Courier', 11), anchor='center', tags='sstatus')
    canvas.create_text(W//2, 192, text="0 / 0 files",
                       fill='#555555', font=('Courier', 10), anchor='center', tags='scount')
    animate_scan(0)

def animate_scan(idx):
    if phase != 1: return
    total = len(scan_files)
    if idx < total:
        fname = scan_files[idx]
        bw = int(796 * idx / total)
        canvas.coords('sbar', W//2-398, 136, W//2-398+bw, 156)
        canvas.itemconfig('sstatus', text=f"Scanning: {fname}")
        canvas.itemconfig('scount',  text=f"{idx} / {total} files")
        result = "OK" if idx < total - 4 else random.choice(["THREAT FOUND","BLOCKED","SUSPICIOUS","ACCESS DENIED"])
        color  = '#00CC44' if result == "OK" else '#FF3300'
        y_pos  = 220 + idx * 22
        if y_pos < H - 60:
            canvas.create_text(W//2-390, y_pos,
                               text=f"  {'[  OK  ]' if result=='OK' else '[THREAT]'}   {fname}   {result}",
                               fill=color, font=('Courier', 10), anchor='w')
        delay = random.randint(900, 1600) if idx < total - 4 else random.randint(400, 700)
        root.after(delay, lambda: animate_scan(idx + 1))
    else:
        canvas.coords('sbar', W//2-398, 136, W//2+398, 156)
        canvas.itemconfig('sstatus', text="Scan complete — threats detected!")
        canvas.itemconfig('scount',  text=f"{total} / {total} files")
        root.after(1800, show_transition)

# ─── TRANSITION PAGE ──────────────────────────────────────────────────────────
def show_transition():
    global phase
    phase = 2
    canvas.delete('all')
    canvas.create_rectangle(0, 0, W, H, fill='#0A0000', outline='')

    # Flicker red border
    canvas.create_rectangle(0, 0, W, H, outline='#FF0000', width=6)
    canvas.create_rectangle(6, 6, W-6, H-6, outline='#880000', width=2)

    canvas.create_text(W//2, H//2 - 80,
                       text="⚠  CRITICAL SECURITY VIOLATION  ⚠",
                       fill='#FF2200', font=('Segoe UI', 32, 'bold'), anchor='center')
    canvas.create_text(W//2, H//2,
                       text="Launcher integrity compromised.\nUnauthorized process injection detected in PixelledAdventure_core.exe",
                       fill='#FF6644', font=('Segoe UI', 16), anchor='center', justify='center')
    canvas.create_text(W//2, H//2 + 100,
                       text="Attempting to terminate...",
                       fill='#AA3300', font=('Courier', 13), anchor='center', tags='ttext')

    flicker_transition(0)

def flicker_transition(tick):
    if phase != 2: return
    msgs = [
        "Attempting to terminate...",
        "Termination failed — process protected",
        "Escalating to kernel level...",
        "System destabilized.",
    ]
    if tick < len(msgs):
        canvas.itemconfig('ttext', text=msgs[tick])
        root.after(700, lambda: flicker_transition(tick + 1))
    else:
        root.after(600, start_chaos)

# ─── CHAOS PHASE ──────────────────────────────────────────────────────────────
error_msgs = [
    "KERNEL_SECURITY_CHECK_FAILURE",
    "ACCESS_VIOLATION at 0x00007FF8A3C1D820",
    "MEMORY_MANAGEMENT — fatal",
    "PAGE_FAULT_IN_NONPAGED_AREA",
    "CRITICAL_PROCESS_DIED",
    "BAD_POOL_HEADER 0x00000019",
    "SYSTEM_THREAD_EXCEPTION_NOT_HANDLED",
    "IRQL_NOT_LESS_OR_EQUAL",
    "UNEXPECTED_KERNEL_MODE_TRAP",
    "DPC_WATCHDOG_VIOLATION",
    "ATTEMPTED_WRITE_TO_READONLY_MEMORY",
    "DRIVER_CORRUPTED_EXPOOL",
]

def spawn_errors(count=0):
    if phase != 3: return
    if count < 40:
        msg = random.choice(error_msgs)
        x   = random.randint(10, W - 440)
        y   = random.randint(10, H - 30)
        col = random.choice(['#FF0000','#FF3300','#CC0000','#FF6600'])
        canvas.create_text(x, y, text=msg, fill=col,
                           font=('Courier', random.randint(8, 13)),
                           anchor='nw', tags='errors')
        canvas.tag_raise('errors')
        root.after(random.randint(150, 380), lambda: spawn_errors(count + 1))

def start_chaos():
    global phase
    phase = 3
    canvas.delete('all')
    root.attributes('-fullscreen', False)
    root.attributes('-topmost', False)
    matrix_loop()
    root.after(600,  spawn_errors)
    root.after(1200, run_popup_sequence)
    root.after(len(popup_messages) * 2200 + 4000, launch_powershell)

# ─── POPUPS ───────────────────────────────────────────────────────────────────
def spawn_popup(title, msg, icon=48):
    icon_name = "Warning" if icon == 48 else "Error" if icon == 16 else "Information"
    ps = f"""Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Media
[System.Media.SystemSounds]::Exclamation.Play()
[System.Windows.Forms.MessageBox]::Show("{msg}", "{title}", [System.Windows.Forms.MessageBoxButtons]::OK, [System.Windows.Forms.MessageBoxIcon]::{icon_name}) | Out-Null
"""
    try:
        tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.ps1', delete=False, encoding='utf-8')
        tmp.write(ps)
        tmp.close()
        subprocess.Popen(
            ['powershell', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden', '-File', tmp.name],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        threading.Timer(30, lambda: os.unlink(tmp.name) if os.path.exists(tmp.name) else None).start()
    except Exception:
        pass

popup_messages = [
    ("Windows Security - Threat Found",
     "Threat detected: Trojan:Win32/Wacatac.H!ml`nFile: PixelledAdventure_Setup.exe`nStatus: Quarantine FAILED - file in use`n`nClick OK to acknowledge.", 16),
    ("McAfee Virus and Threat Protection",
     "Real-Time Scanning has blocked an unrecognized file.`nFile: PixelledAdventure_Setup.exe`nThreat: Trojan.Generic.PixelledAdventure [HIGH RISK]`nPublisher: UNVERIFIED", 48),
    ("Windows Security - Threat Blocked",
     "Threat detected: Behavior:Win32/Injection.A`nFile: pixelled_assets.pak`nStatus: Blocked - access denied`n`nYour PC may be at risk.", 16),
    ("Microsoft Defender SmartScreen",
     "Windows protected your PC.`n`nSmartScreen prevented an unrecognized app from starting.`nApp: PixelledAdventure_Setup.exe`nPublisher: Unknown`n`nClick OK to dismiss.", 48),
    ("McAfee Virus and Threat Protection",
     "CRITICAL: 3 threats found on your system.`nImmediate action required.`n`nFile: PixelledAdventure_launcher.dll`nThreat: HackTool.Generic [SEVERE]`nRecommendation: Quarantine immediately.", 16),
    ("Windows Security - Critical Alert",
     "Threat detected: HackTool:Win32/RemoteExec`nFile: PixelledAdventure_core.exe`nStatus: Removal FAILED - reboot required`n`nYour system may be compromised.", 16),
    ("Windows Security - Threat Blocked",
     "Threat detected: Exploit:Win32/CVE-2024-1234`nFile: world_generator.dll`nStatus: Blocked - insufficient permissions`n`nContact your system administrator.", 48),
    ("McAfee - Your PC May Be At Risk",
     "Unverified software is attempting to modify system files.`nFile: netcode_v2.dll`nRisk Level: HIGH`n`nThis software has not been verified by McAfee.", 48),
]

def run_popup_sequence(idx=0):
    if idx >= len(popup_messages): return
    title, msg, icon = popup_messages[idx]
    spawn_popup(title, msg, icon)
    root.after(2200, lambda: run_popup_sequence(idx + 1))
def launch_powershell():
    global phase
    phase = 4

    ps_script = r"""
$host.UI.RawUI.WindowTitle = "Windows PowerShell"
$host.UI.RawUI.BackgroundColor = "Black"
$host.UI.RawUI.ForegroundColor = "Green"
try {
    $sz = $host.UI.RawUI.MaxWindowSize
    $host.UI.RawUI.BufferSize  = New-Object System.Management.Automation.Host.Size($sz.Width, 9999)
    $host.UI.RawUI.WindowSize  = $sz
} catch {}
Clear-Host

function TL($line, $color, $delay) {
    foreach ($ch in $line.ToCharArray()) {
        Write-Host $ch -NoNewline -ForegroundColor $color
        Start-Sleep -Milliseconds $delay
    }
    Write-Host ""
}

TL "[*] Initialising remote access framework..."              Green   28; Start-Sleep -Milliseconds 150
TL "[*] Bypassing Windows Defender real-time protection..."   Green   28; Start-Sleep -Milliseconds 150
TL "[+] Protection suspended successfully."                   Cyan    22; Start-Sleep -Milliseconds 600
TL "[*] Accessing system firmware..."                         Green   28; Start-Sleep -Milliseconds 150
TL "[*] Injecting payload into PixelledAdventure_core.exe..." Green   28; Start-Sleep -Milliseconds 150
TL "[+] Remote shell established on port 4444."               Cyan    22; Start-Sleep -Milliseconds 600
TL "[*] Installing keylogger module..."                       Yellow  28; Start-Sleep -Milliseconds 150
TL "[*] Escalating privileges to NT AUTHORITY\SYSTEM..."      Yellow  28; Start-Sleep -Milliseconds 150
TL "[+] Privilege escalation successful."                     Yellow  20; Start-Sleep -Milliseconds 600
TL "[*] Exfiltrating saved passwords from browser cache..."   Red     25; Start-Sleep -Milliseconds 150
TL "[*] Scanning for cryptocurrency wallets..."               Red     25; Start-Sleep -Milliseconds 150
TL "[*] Uploading collected data to 185.220.101.47:4444..."   Red     25; Start-Sleep -Milliseconds 150
TL "[+] Upload complete. 14.2 MB transferred."                Red     20; Start-Sleep -Milliseconds 150
TL "[*] Wiping event logs to cover tracks..."                 DarkRed 25; Start-Sleep -Milliseconds 150
TL "[*] Scheduling persistence on next boot..."               DarkRed 25; Start-Sleep -Milliseconds 150
TL "[+] Done. System fully compromised. Have a great day! :)" DarkRed 20
Start-Sleep -Seconds 3
"""

    try:
        tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.ps1', delete=False, encoding='utf-8')
        tmp.write(ps_script)
        tmp.close()
        subprocess.Popen(
            'start /MAX "" powershell -ExecutionPolicy Bypass -File "' + tmp.name + '"',
            shell=True
        )
        root.after(800, root.iconify)
    except Exception:
        pass
    def restore_and_bsod():
        try: root.deiconify()
        except: pass
        root.attributes('-fullscreen', True)
        root.attributes('-topmost', True)
        root.after(400, show_bsod)
    root.after(52000, restore_and_bsod)


# ─── BSOD ─────────────────────────────────────────────────────────────────────
def draw_qr(qr_x, qr_y, cell=4):
    for r, row in enumerate(QR_MATRIX):
        for c, val in enumerate(row):
            if val:
                x0 = qr_x + c * cell
                y0 = qr_y + r * cell
                canvas.create_rectangle(x0, y0, x0+cell, y0+cell, fill='black', outline='')

def show_bsod():
    global phase
    phase = 5
    canvas.delete('all')
    canvas.create_rectangle(0, 0, W, H, fill='#0078D7', outline='')

    SAD_X = int(W * 0.12)
    canvas.create_text(SAD_X, int(H*0.22), text=":(",
                       fill='white', font=('Segoe UI', 110, 'bold'), anchor='w')
    canvas.create_text(SAD_X, int(H*0.46),
                       text="Your PC ran into a problem and needs to restart.\nWe're just collecting some error info, and then\nwe'll restart for you.",
                       fill='white', font=('Segoe UI', 20), anchor='w', justify='left')
    canvas.create_text(SAD_X, int(H*0.63), text="0% complete",
                       fill='white', font=('Segoe UI', 18), anchor='w', tags='bpct')
    canvas.create_text(SAD_X, int(H*0.80),
                       text="For more information about this issue and possible fixes, visit",
                       fill='white', font=('Segoe UI', 12), anchor='w')
    canvas.create_text(SAD_X, int(H*0.84),
                       text="https://www.windows.com/stopcode",
                       fill='white', font=('Segoe UI', 12), anchor='w')
    canvas.create_text(SAD_X, int(H*0.90),
                       text="If you call a support person, give them this info:",
                       fill='white', font=('Segoe UI', 12), anchor='w')
    canvas.create_text(SAD_X, int(H*0.94), text="Stop code:   CRITICAL_PROCESS_DIED",
                       fill='white', font=('Segoe UI', 12, 'bold'), anchor='w')
    canvas.create_text(SAD_X, int(H*0.97), text="What failed:  PixelledAdventure_core.exe",
                       fill='white', font=('Segoe UI', 12), anchor='w')

    # Real QR code
    qr_size = len(QR_MATRIX) * 4  # 37 cells * 4px = 148px
    qr_x = W - qr_size - 40
    qr_y = int(H * 0.72)
    canvas.create_rectangle(qr_x-4, qr_y-4, qr_x+qr_size+4, qr_y+qr_size+4,
                             fill='white', outline='')
    draw_qr(qr_x, qr_y, cell=4)

    animate_bsod(0)

def animate_bsod(pct):
    if pct <= 100:
        canvas.itemconfig('bpct', text=f"{pct}% complete")
        root.after(60, lambda: animate_bsod(pct + 1))
    else:
        root.after(1500, show_reveal)

# ─── REVEAL — animated falling confetti ───────────────────────────────────────
confetti_particles = []

class Particle:
    def __init__(self):
        self.reset(start=True)

    def reset(self, start=False):
        self.x  = random.uniform(0, W)
        self.y  = random.uniform(-H, 0) if start else random.uniform(-100, -10)
        self.vx = random.uniform(-1.5, 1.5)
        self.vy = random.uniform(6, 14)
        self.color = random.choice(['#FF3366','#FFD600','#00E5FF','#69FF47',
                                    '#FF6D00','#D500F9','#FF4081','#1DE9B6','#FFFFFF'])
        self.shape = random.randint(0, 2)   # 0=rect 1=oval 2=triangle
        self.w  = random.randint(6, 16)
        self.h  = random.randint(4, 10)
        self.id = None
        self.rot = random.uniform(0, 360)
        self.drot = random.uniform(-4, 4)

def show_reveal():
    global phase
    phase = 6
    canvas.delete('all')

    # Draw background to a tag so we can keep it at the bottom permanently
    for i in range(H):
        t = i / H
        canvas.create_line(0, i, W, i,
                           fill=f'#{int(8+t*4):02X}{int(6+t*4):02X}{int(18+t*10):02X}',
                           tags='bg')

    # Gold pill title
    pill_w, pill_h = 860, 110
    px, py = W//2 - pill_w//2, H//2 - 230
    for glow in range(18, 0, -1):
        canvas.create_rectangle(px-glow, py-glow, px+pill_w+glow, py+pill_h+glow,
                                 fill='#FFD600', outline='',
                                 stipple='gray25' if glow > 10 else '', tags='ui')
    canvas.create_rectangle(px, py, px+pill_w, py+pill_h, fill='#FFD600', outline='', tags='ui')
    canvas.create_text(W//2+2, py+pill_h//2+2, text="APRIL FOOLS  🎉",
                       fill='#8B6000', font=('Segoe UI', 58, 'bold'), anchor='center', tags='ui')
    canvas.create_text(W//2,   py+pill_h//2,   text="APRIL FOOLS  🎉",
                       fill='#1A1000', font=('Segoe UI', 58, 'bold'), anchor='center', tags='ui')
    canvas.create_line(W//2-380, H//2-88, W//2+380, H//2-88, fill='#2A2A4A', tags='ui')
    canvas.create_text(W//2, H//2-52, text="Your PC is completely fine...",
                       fill='#FFFFFF', font=('Segoe UI', 28, 'bold'), anchor='center', tags='ui')
    canvas.create_text(W//2, H//2+18,
                       text=f"Orchestrated by  {AUTHOR_NAME}  with zero remorse ",
                       fill='#9090B0', font=('Segoe UI', 17), anchor='center', tags='ui')

    pill_data = [
        ("No malware", "#1A2A1A", "#00C853"),
        ("No BSOD",    "#1A1A2A", "#448AFF"),
        ("No virus",   "#2A1A1A", "#FF1744"),
    ]
    pill_y  = H//2 + 100
    start_x = W//2 - 280
    for i, (label, bg, accent) in enumerate(pill_data):
        px2 = start_x + i * 280
        canvas.create_rectangle(px2-110, pill_y-24, px2+110, pill_y+24,
                                 fill=bg, outline=accent, width=2, tags='ui')
        canvas.create_text(px2, pill_y, text=f"✓  {label}",
                           fill=accent, font=('Segoe UI', 13, 'bold'), anchor='center', tags='ui')
    canvas.create_text(W//2, H//2+178,
                       text="Just uhh dont leak ts hype it up so more people experience terror",
                       fill="#FFFFFF", font=('Segoe UI', 13), anchor='center', tags='ui')
    canvas.create_text(W//2, H-36,
                       text="press the windows key then just hover over the launcher to close   •   Happy April Fools",
                       fill="#FFFFFF", font=('Segoe UI', 11), anchor='center', tags='ui')

    # Spawn confetti particles
    for _ in range(220):
        confetti_particles.append(Particle())

    root.focus_force()
    confetti_loop()

def confetti_loop():
    if phase != 6: return
    canvas.delete('confetti')
    for p in confetti_particles:
        p.x  += p.vx
        p.y  += p.vy
        p.vx += random.uniform(-0.1, 0.1)
        if p.y > H + 20:
            p.reset()

        x, y = p.x, p.y
        w2, h2 = p.w / 2, p.h / 2

        if p.shape == 0:
            canvas.create_rectangle(x-w2, y-h2, x+w2, y+h2,
                                     fill=p.color, outline='', tags='confetti')
        elif p.shape == 1:
            canvas.create_oval(x-w2, y-h2, x+w2, y+h2,
                               fill=p.color, outline='', tags='confetti')
        else:
            canvas.create_polygon(x, y-h2, x+w2, y+h2, x-w2, y+h2,
                                   fill=p.color, outline='', tags='confetti')

    # bg at bottom, confetti above bg, ui text always on top
    canvas.tag_lower('bg')
    canvas.tag_raise('confetti')
    canvas.tag_raise('ui')
    root.after(12, confetti_loop)

# ─── BOOT ─────────────────────────────────────────────────────────────────────
root.bind('<Escape>', lambda e: root.destroy())
canvas.bind('<Escape>', lambda e: root.destroy())
root.focus_force()

show_loading()
root.after(400, lambda: animate_loading(0))
schedule_toasts()
root.mainloop()

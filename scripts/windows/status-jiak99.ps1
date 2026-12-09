# Jiak99 status report (docs/LAPTOP-INSTALL.md D4): settings, health, Outlook check, database counts,
# auto-start, backups and the newest error log, written to jiak99-status.txt on the Desktop.
# Keep it READ-ONLY (it must never change the app, the database or Outlook) and keep secrets and
# customer details out of what it prints: the owner sends the file on.
# A plain .ps1 on purpose: a .bat that runs PowerShell from its own text was quarantined by Norton.
# Run it like the other scripts, or right-click it and choose "Run with PowerShell".
Write-Output "Collecting Jiak99 status. This takes about a minute..."
$app = [Environment]::GetEnvironmentVariable("JIAK_APP_DIR", "User")
if (-not $app) { $app = "C:\Jiak99\app" }
$out = Join-Path ([Environment]::GetFolderPath("Desktop")) "jiak99-status.txt"
$py = @'
import os, sqlite3
path = os.environ["DATABASE_URL"].split("///", 1)[1]
db = sqlite3.connect("file:" + path + "?mode=ro", uri=True)
def show(label, sql):
    try:
        print(label, db.execute(sql).fetchall())
    except Exception as error:
        print(label, "ERROR", error)
show("bookings by status:", "select status, count(*) from bookings group by status")
show("from today, by status:", "select status, count(*) from bookings where date >= date('now','localtime') group by status")
show("taken over from Outlook:", "select count(*) from bookings where source_event_id is not null")
show("first/last booking date:", "select min(date), max(date) from bookings")
show("past_bookings:", "select status, count(*) from past_bookings group by status")
show("outlook_state:", "select last_write_ok, last_read_ok, last_error, last_error_at, sync_paused from outlook_state")
show("dates waiting for Outlook:", "select date, since from outlook_pending order by date")
show("Outlook flags:", "select outcome, count(*) from outlook_flags group by outcome")
show("backup_state:", "select last_ok, last_file, last_error from backup_state")
show("locked days:", "select count(distinct date) from sessions where status = 'locked'")
'@
& {
  "== Date";  Get-Date -Format "yyyy-MM-dd HH:mm"
  "== Code ($app)"
  git -C $app log -1 --format="%h %ad %s" --date=short
  git -C $app branch --show-current
  "-- changed files (blank = none):"
  git -C $app status --short
  "== Settings (no secrets)"
  foreach ($n in "JIAK_APP_DIR","DATABASE_URL","JIAK_BACKUP_DIR","GRAPH_MODE","BOOKINGS_MAILBOX","AZURE_CLIENT_SECRET_EXPIRES","OUTLOOK_SWEEP_MINUTES") {
    "$n = " + [Environment]::GetEnvironmentVariable($n, "User") }
  "AZURE_CLIENT_SECRET set: " + [bool][Environment]::GetEnvironmentVariable("AZURE_CLIENT_SECRET", "User")
  "== Health"
  try { (Invoke-WebRequest http://127.0.0.1:8000/api/health -UseBasicParsing).Content }
  catch { "Not OK: " + $_.ErrorDetails.Message + " " + $_.Exception.Message }
  "== Outlook check (read-only)"
  Push-Location $app; uv run --no-sync outlook-check; Pop-Location
  "== Database"
  Push-Location $app; $py | uv run --no-sync python -; Pop-Location
  "== Auto-start"
  Get-ScheduledTask | Where-Object TaskName -like "*Jiak99*" | Select-Object TaskName, State | Format-Table | Out-String
  "== Newest backups"
  $backups = [Environment]::GetEnvironmentVariable("JIAK_BACKUP_DIR", "User")
  if ($backups) { Get-ChildItem $backups | Sort-Object LastWriteTime -Descending | Select-Object -First 3 Name, LastWriteTime, Length | Format-Table | Out-String }
  "== Newest error log (last 30 lines)"
  Get-ChildItem "$env:LOCALAPPDATA\Jiak99\logs" -Filter "*.err" | Sort-Object LastWriteTime -Descending | Select-Object -First 1 | Get-Content -Tail 30
} *>&1 | Out-File $out -Encoding utf8
"Written: $out  (read it before sending: error lines may mention a booking)"
Start-Process notepad.exe $out
Read-Host "Done. Press Enter to close this window"

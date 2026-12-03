# -*- coding: utf-8 -*-
"""
Новые разделы для Wexxy Tweaker: «Видеокарта» и «Фортнайт».

Формат точно такой же, как у остальных твиков в программе:
    T(sec, id, name, desc, risky, oneshot, actions)
    reg(hive, path, name, value, rtype, default)
    sh(apply, revert) / ps(apply, revert)

Как вставить (в исходнике WexxyyTweaker.py):
  1. Рядом с остальными секциями объявить:
         GPU_SEC = "Видеокарта"
         FN2_SEC = "Фортнайт"
     и добавить обе строки в список SECTIONS (туда же, где стоят остальные).
  2. Вставить блок TWEAKS ниже ПОСЛЕ всех существующих T(...) вызовов
     (до функции load_state / main — там, где список TWEAKS уже заполнен).
  3. Если в SECTIONS секции выводятся по порядку — раздел появится
     во вкладке «Твики» автоматически.
"""

# ---------------------------------------------------------------- Видеокарта
GPU_SEC = "Видеокарта"

T(GPU_SEC, "gpu_gamemode", "Игровой режим Windows",
  "Windows выделяет игре больше ресурсов процессора и видеокарты, пока она запущена.",
  False, False,
  [reg("HKCU", r"Software\Microsoft\GameBar", "AutoGameModeEnabled", 1, "DWORD", 0),
   reg("HKCU", r"Software\Microsoft\GameBar", "AllowAutoGameMode", 1, "DWORD", 0)])

T(GPU_SEC, "gpu_gamebar_capture", "Выключить запись Xbox Game Bar",
  "Фоновая запись экрана (Win+G) не нагружает видеокарту во время игры.",
  False, False,
  [reg("HKCU", r"Software\Microsoft\Windows\CurrentVersion\GameDVR", "AppCaptureEnabled", 0, "DWORD", 1)])

T(GPU_SEC, "gpu_gamebar_hist", "Выключить фоновую запись (Game DVR)",
  "Windows перестаёт постоянно писать последние минуты игрового процесса.",
  False, False,
  [reg("HKCU", r"Software\Microsoft\Windows\CurrentVersion\GameDVR", "HistoricalCaptureEnabled", 0, "DWORD", 1),
   reg("HKCU", r"System\GameConfigStore", "GameDVR_Enabled", 0, "DWORD", 1)])

T(GPU_SEC, "gpu_fso_global", "Отключить оптимизацию полного экрана (глобально)",
  "Игры в полноэкранном режиме не переводятся в «полуоконный» — меньше задержка вывода кадра.",
  False, False,
  [reg("HKCU", r"System\GameConfigStore", "GameDVR_FSEBehaviorMode", 2, "DWORD", 0),
   reg("HKCU", r"System\GameConfigStore", "GameDVR_DXGIHonorFSEWindowsCompatible", 1, "DWORD", 0)])

T(GPU_SEC, "gpu_tdr", "Увеличить таймаут драйвера видеокарты (TdrDelay = 8 с)",
  "Видеокарта под нагрузкой не сбрасывает драйвер при кратковременных зависаниях. Против чёрных экранов и вылетов. Нужна перезагрузка.",
  False, False,
  [reg("HKLM", r"SYSTEM\CurrentControlSet\Control\GraphicsDrivers", "TdrDelay", 8, "DWORD", 2)])

T(GPU_SEC, "gpu_msi", "Режим MSI для видеокарты",
  "Прерывания видеокарты идут по MSI вместо линий IRQ — меньше задержка обработки кадров. Нужна перезагрузка.",
  False, False,
  [ps("Get-PnpDevice -Class Display -ErrorAction SilentlyContinue | ForEach-Object { $p = \"HKLM:\\SYSTEM\\CurrentControlSet\\Enum\\$($_.InstanceId)\\Device Parameters\\Interrupt Management\\MessageSignaledInterruptProperties\"; if (-not (Test-Path $p)) { New-Item -Path $p -Force | Out-Null }; Set-ItemProperty -Path $p -Name MSISupported -Value 1 -Type DWord }",
      "Get-PnpDevice -Class Display -ErrorAction SilentlyContinue | ForEach-Object { $p = \"HKLM:\\SYSTEM\\CurrentControlSet\\Enum\\$($_.InstanceId)\\Device Parameters\\Interrupt Management\\MessageSignaledInterruptProperties\"; if (Test-Path $p) { Set-ItemProperty -Path $p -Name MSISupported -Value 0 -Type DWord } }")])

T(GPU_SEC, "gpu_hpref_high", "Режим «Максимальная производительность» (план питания)",
  "Схема питания High performance: процессор и видеокарта не снижают частоту в простое.",
  False, False,
  [sh("powercfg -setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c",
      "powercfg -setactive 381b4222-f694-41f0-9685-ff5bb260df2e")])

T(GPU_SEC, "gpu_transparency", "Отключить прозрачность окон",
  "Меньше композиции в DWM — немного меньше нагрузки на видеокарту в играх и при работе с окнами.",
  False, False,
  [reg("HKCU", r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize", "EnableTransparency", 0, "DWORD", 1)])

T(GPU_SEC, "gpu_anim", "Отключить анимацию окон",
  "Окна не «плывут» при сворачивании и открытии — меньше лишней отрисовки.",
  False, False,
  [reg("HKCU", r"Control Panel\Desktop\WindowMetrics", "MinAnimate", "0", "SZ", "1")])

T(GPU_SEC, "gpu_visualfx", "Визуальные эффекты: «Обеспечить наилучшую производительность»",
  "Отключает тени, плавность и прочие эффекты Explorer. Видеокарта занята игрой, а не интерфейсом.",
  False, False,
  [reg("HKCU", r"Software\Microsoft\Windows\CurrentVersion\Explorer\VisualEffects", "VisualFXSetting", 2, "DWORD", 0)])

T(GPU_SEC, "gpu_mpo", "Отключить Multiplane Overlay (MPO)",
  "Лечит мерцание и микрофризы на некоторых конфигурациях NVIDIA/AMD. Включайте только при таких симптомах. Нужна перезагрузка.",
  True, False,
  [reg("HKLM", r"SOFTWARE\Microsoft\Windows\Dwm", "OverlayTestMode", 5, "DWORD", 0)])

# ------------------------------------------------------------------ Фортнайт
FN2_SEC = "Фортнайт"

# --- Приоритет процесса игры (IFEO PerfOptions) ---
_IFEO = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options"

T(FN2_SEC, "fnl_ifeo_cpu", "Высокий приоритет процессора для Fortnite",
  "Игровой процесс получает приоритет High при каждом запуске, без ручной правки в диспетчере задач.",
  False, False,
  [reg("HKLM", _IFEO + r"\FortniteClient-Win64-Shipping.exe\PerfOptions", "CpuPriorityClass", 3, "DWORD", 0)])

T(FN2_SEC, "fnl_ifeo_io", "Высокий приоритет дисковых операций для Fortnite",
  "Подгрузка текстур и карт идёт с приоритетом High — меньше подлагиваний при входе в матч.",
  False, False,
  [reg("HKLM", _IFEO + r"\FortniteClient-Win64-Shipping.exe\PerfOptions", "IoPriority", 3, "DWORD", 0)])

T(FN2_SEC, "fnl_ifeo_page", "Приоритет страниц памяти для Fortnite",
  "Память игры реже выгружается в файл подкачки, когда система занята.",
  False, False,
  [reg("HKLM", _IFEO + r"\FortniteClient-Win64-Shipping.exe\PerfOptions", "PagePriority", 5, "DWORD", 5)])

T(FN2_SEC, "fnl_ifeo_launcher", "Высокий приоритет лаунчера Fortnite",
  "Лаунчер не тормозит запуск и переключение между экранами.",
  False, False,
  [reg("HKLM", _IFEO + r"\FortniteLauncher.exe\PerfOptions", "CpuPriorityClass", 3, "DWORD", 0)])

# --- Защитник Windows ---
T(FN2_SEC, "fnl_defender", "Исключить папку Fortnite из проверки Защитника",
  "Антивирус не сканирует файлы игры в реальном времени — меньше подвисаний при загрузке текстур и шейдеров.",
  True, False,
  [ps("Add-MpPreference -ExclusionPath 'C:\\Program Files\\Epic Games\\Fortnite' -ErrorAction SilentlyContinue",
      "Remove-MpPreference -ExclusionPath 'C:\\Program Files\\Epic Games\\Fortnite' -ErrorAction SilentlyContinue")])

T(FN2_SEC, "fnl_def_epic", "Исключить папку Epic Games Launcher из проверки",
  "Лаунчер и обновления не проверяются в реальном времени.",
  True, False,
  [ps("Add-MpPreference -ExclusionPath 'C:\\Program Files (x86)\\Epic Games' -ErrorAction SilentlyContinue",
      "Remove-MpPreference -ExclusionPath 'C:\\Program Files (x86)\\Epic Games' -ErrorAction SilentlyContinue")])

T(FN2_SEC, "fnl_def_proc", "Исключить процесс Fortnite из проверки Защитника",
  "Процесс игры не проверяется при каждом обращении к памяти и файлам.",
  True, False,
  [ps("Add-MpPreference -ExclusionProcess 'FortniteClient-Win64-Shipping.exe' -ErrorAction SilentlyContinue",
      "Remove-MpPreference -ExclusionProcess 'FortniteClient-Win64-Shipping.exe' -ErrorAction SilentlyContinue")])

# --- Сеть и задержка ---
T(FN2_SEC, "fnl_ipv4_pref", "Предпочитать IPv4 вместо IPv6",
  "Соединения с серверами Fortnite не тратят время на попытки IPv6. Нужна перезагрузка.",
  False, False,
  [reg("HKLM", r"SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters", "DisabledComponents", 32, "DWORD", 0)])

T(FN2_SEC, "fnl_tcp_autotune", "Автонастройка TCP: normal",
  "Стабильное окно приёма TCP без лишних ограничений со стороны системы.",
  False, False,
  [sh("netsh int tcp set global autotuninglevel=normal", "netsh int tcp set global autotuninglevel=normal")])

T(FN2_SEC, "fnl_ctcp", "Алгоритм перегрузки CTCP",
  "Более агрессивное управление потоком данных на быстрых каналах.",
  False, False,
  [sh("netsh int tcp set supplemental internet congestionprovider=ctcp",
      "netsh int tcp set supplemental internet congestionprovider=newreno")])

T(FN2_SEC, "fnl_timestamps", "Отключить метки времени TCP",
  "Меньше служебных данных в каждом пакете игрового трафика.",
  False, False,
  [sh("netsh int tcp set global timestamps=disabled", "netsh int tcp set global timestamps=default")])

T(FN2_SEC, "fnl_chimney", "Отключить TCP Chimney",
  "Разгрузка TCP на сетевую карту отключена — меньше сюрпризов с драйверами.",
  False, False,
  [sh("netsh int tcp set global chimney=disabled", "netsh int tcp set global chimney=automatic")])

T(FN2_SEC, "fnl_eee", "Отключить Energy Efficient Ethernet",
  "Сетевая карта не переходит в энергосберегающий режим между пакетами.",
  False, False,
  [ps("Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Energy Efficient Ethernet' -DisplayValue 'Disabled' -ErrorAction SilentlyContinue }",
      "Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Energy Efficient Ethernet' -DisplayValue 'Enabled' -ErrorAction SilentlyContinue }")])

T(FN2_SEC, "fnl_green", "Отключить Green Ethernet",
  "Сетевая карта не снижает скорость линка ради экономии энергии.",
  False, False,
  [ps("Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Green Ethernet' -DisplayValue 'Disabled' -ErrorAction SilentlyContinue }",
      "Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Green Ethernet' -DisplayValue 'Enabled' -ErrorAction SilentlyContinue }")])

T(FN2_SEC, "fnl_flowctrl", "Отключить Flow Control сетевой карты",
  "Карта не ставит трафик на паузу — стабильнее задержка при нагрузке.",
  False, False,
  [ps("Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Flow Control' -DisplayValue 'Disabled' -ErrorAction SilentlyContinue }",
      "Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Flow Control' -DisplayValue 'Rx & Tx Enabled' -ErrorAction SilentlyContinue }")])

T(FN2_SEC, "fnl_intmod", "Отключить Interrupt Moderation",
  "Сетевая карта сообщает о пакетах сразу, без буферизации. Ниже задержка, выше нагрузка на процессор.",
  True, False,
  [ps("Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Interrupt Moderation' -DisplayValue 'Disabled' -ErrorAction SilentlyContinue }",
      "Get-NetAdapter | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Interrupt Moderation' -DisplayValue 'Enabled' -ErrorAction SilentlyContinue }")])

T(FN2_SEC, "fnl_wifi_ps", "Отключить энергосбережение Wi-Fi адаптера",
  "Беспроводная карта не «засыпает» между пакетами — стабильнее пинг по Wi-Fi.",
  False, False,
  [ps("Get-NetAdapter | Where-Object { $_.InterfaceDescription -match 'Wi-Fi|Wireless' } | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Power Saving Mode' -DisplayValue 'Disabled' -ErrorAction SilentlyContinue }",
      "Get-NetAdapter | Where-Object { $_.InterfaceDescription -match 'Wi-Fi|Wireless' } | ForEach-Object { Set-NetAdapterAdvancedProperty -Name $_.Name -DisplayName 'Power Saving Mode' -DisplayValue 'Medium Power Saving' -ErrorAction SilentlyContinue }")])

T(FN2_SEC, "fnl_dns_flush", "Сбросить кэш DNS (разово)",
  "Удаляет устаревшие адреса серверов — заново подбирается ближайший дата-центр.",
  False, True,
  [sh("ipconfig /flushdns", "ipconfig /flushdns")])

# --- Службы, мешающие игре ---
T(FN2_SEC, "fnl_svc_wsearch", "Отключить службу поиска Windows",
  "Индексация файлов не работает в фоне во время игры.",
  False, False,
  [sh("sc stop WSearch & sc config WSearch start= disabled",
      "sc config WSearch start= delayed-auto & sc start WSearch")])

T(FN2_SEC, "fnl_svc_sysmain", "Отключить службу SysMain (Superfetch)",
  "Фоновая предзагрузка программ не конкурирует с игрой за диск и память.",
  False, False,
  [sh("sc stop SysMain & sc config SysMain start= disabled",
      "sc config SysMain start= auto & sc start SysMain")])

T(FN2_SEC, "fnl_svc_diag", "Отключить телеметрию DiagTrack",
  "Служба сбора диагностических данных не работает в фоне.",
  False, False,
  [sh("sc stop DiagTrack & sc config DiagTrack start= disabled",
      "sc config DiagTrack start= auto & sc start DiagTrack")])

T(FN2_SEC, "fnl_svc_dmwap", "Отключить dmwappushservice",
  "Служба телеметрии мобильных устройств не запускается в фоне.",
  False, False,
  [sh("sc stop dmwappushservice & sc config dmwappushservice start= disabled",
      "sc config dmwappushservice start= demand")])

T(FN2_SEC, "fnl_svc_wer", "Отключить службу отчётов об ошибках",
  "Windows не собирает и не отправляет отчёты о сбоях во время игры.",
  False, False,
  [sh("sc stop WerSvc & sc config WerSvc start= disabled",
      "sc config WerSvc start= demand")])

T(FN2_SEC, "fnl_svc_maps", "Отключить MapsBroker",
  "Служба фоновой загрузки карт Windows не работает.",
  False, False,
  [sh("sc stop MapsBroker & sc config MapsBroker start= disabled",
      "sc config MapsBroker start= delayed-auto")])

T(FN2_SEC, "fnl_svc_spooler", "Отключить службу печати (Spooler)",
  "Не нужна, если нет принтера. Не включайте, если печатаете.",
  True, False,
  [sh("sc stop Spooler & sc config Spooler start= disabled",
      "sc config Spooler start= auto & sc start Spooler")])

# --- Питание ---
T(FN2_SEC, "fnl_usb_susp", "Отключить выборочную приостановку USB",
  "Мышь и клавиатура не уходят в спящий режим между нажатиями. Схема питания: от сети.",
  False, False,
  [sh("powercfg -setacvalueindex SCHEME_CURRENT 2a737441-1930-4402-8d77-b2bebba308a3 48e6b7a6-50f5-4782-a5d4-53bb8f07e226 0 & powercfg -setactive SCHEME_CURRENT",
      "powercfg -setacvalueindex SCHEME_CURRENT 2a737441-1930-4402-8d77-b2bebba308a3 48e6b7a6-50f5-4782-a5d4-53bb8f07e226 1 & powercfg -setactive SCHEME_CURRENT")])

T(FN2_SEC, "fnl_disk_timeout", "Диск не отключается при простое",
  "Жёсткий диск и SSD не уходят в сон — нет задержки на «пробуждение» при загрузке карты.",
  False, False,
  [sh("powercfg -setacvalueindex SCHEME_CURRENT 0012ee47-9041-4b5d-9b77-535fba8b1442 6738e2c4-e8a5-4a42-b16a-e040e769756e 0 & powercfg -setactive SCHEME_CURRENT",
      "powercfg -setacvalueindex SCHEME_CURRENT 0012ee47-9041-4b5d-9b77-535fba8b1442 6738e2c4-e8a5-4a42-b16a-e040e769756e 1200 & powercfg -setactive SCHEME_CURRENT")])

T(FN2_SEC, "fnl_sleep_off", "Не переходить в сон от сети",
  "Компьютер не засыпает посреди матча.",
  False, False,
  [sh("powercfg -setacvalueindex SCHEME_CURRENT 238c9fa8-0aad-41ed-83f4-97be242c8f20 29f6c1db-86da-48c5-9fdb-f2b67b1f44da 0 & powercfg -setactive SCHEME_CURRENT",
      "powercfg -setacvalueindex SCHEME_CURRENT 238c9fa8-0aad-41ed-83f4-97be242c8f20 29f6c1db-86da-48c5-9fdb-f2b67b1f44da 1800 & powercfg -setactive SCHEME_CURRENT")])

# --- Фон и интерфейс ---
T(FN2_SEC, "fnl_edge_startup", "Отключить Microsoft Edge Startup Boost",
  "Edge не предзагружается при входе в систему и не занимает память.",
  False, False,
  [reg("HKLM", r"SOFTWARE\Policies\Microsoft\Edge", "StartupBoostEnabled", 0, "DWORD", 1)])

T(FN2_SEC, "fnl_edge_bg", "Отключить фоновую работу Edge",
  "Edge не работает в фоне после закрытия окна.",
  False, False,
  [reg("HKLM", r"SOFTWARE\Policies\Microsoft\Edge", "BackgroundModeEnabled", 0, "DWORD", 1)])

T(FN2_SEC, "fnl_menu_delay", "Убрать задержку меню (0 мс)",
  "Меню открываются сразу, без искусственной паузы.",
  False, False,
  [reg("HKCU", r"Control Panel\Desktop", "MenuShowDelay", "0", "SZ", "400")])

# --- Разовая очистка кэша шейдеров ---
T(FN2_SEC, "fnl_cache_d3d", "Очистить кэш шейдеров D3D (разово)",
  "Система пересоздаст кэш при следующем запуске игры. Первый запуск может быть чуть дольше.",
  False, True,
  [sh('cmd /c "rd /s /q %LOCALAPPDATA%\\D3DSCache"', 'cmd /c "echo ok"')])

T(FN2_SEC, "fnl_cache_amd", "Очистить кэш шейдеров AMD (разово)",
  "Для видеокарт AMD. Драйвер пересоздаст кэш при следующем запуске игры.",
  False, True,
  [sh('cmd /c "rd /s /q %LOCALAPPDATA%\\AMD\\DxCache"', 'cmd /c "echo ok"')])

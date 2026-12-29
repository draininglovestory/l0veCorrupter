![l0veCorrupter](assets/l0ve.png)
# l0veCorrupter

<details>
<summary>:ru: RUS</summary>

Программа для создания глитч-датамош эффекта у медиа файлов, путём повреждения исходных байтов. Сделана с использованием wxPython 
## Возможности
- Повреждение случайных байтов
- Повреждение случайных блоков
- Поддерживает аудио, видео и фото
- Только Windows :D
## Установка
Для запуска скачайте последний релиз из [Releases](https://github.com/draininglovestory/l0veCorrupter/releases/)

Ручная сборка:
- Python 3.10+
- wxPython
- Pillow
- ffmpeg (Скачайте FFmpeg essentials из интернета и положите ```ffmpeg.exe``` в папку ```bin/```)
- pyinstaller

```powershell
git clone https://github.com/draininglovestory/l0veCorrupter
cd l0veCorrupter
pyinstaller --onefile --windowed --name l0veCorrupter --icon assets/icon.png --add-binary "bin/ffmpeg.exe;bin" --add-data "assets;assets" main.py
```

</details>

<details>
<summary>:us: ENG</summary>

A glitch art utility that creates a datamosh effect in media files by corrupting bytes. Built with wxPython
## Features
- Random point byte corruption
- Random block corruption
- Supports image, video, and audio files
- Windows only
## Installation
Download latest release from [Releases](https://github.com/draininglovestory/l0veCorrupter/releases/)

Build manually:
- Python 3.10+
- wxPython
- Pillow
- ffmpeg (Download FFmpeg essentials from internet, extract it, and place ```ffmpeg.exe``` into ```bin/``` folder)
- pyinstaller

```powershell
git clone https://github.com/draininglovestory/l0veCorrupter
cd l0veCorrupter
pyinstaller --onefile --windowed --name l0veCorrupter --icon assets/icon.png --add-binary "bin/ffmpeg.exe;bin" --add-data "assets;assets" main.py
```

</details>

<details>
<summary>Screenshot</summary>

![Screenshot](assets/screenshot.png)

</details>
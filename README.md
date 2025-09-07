# Small Tools

Here, you'll find a few useful tools that I've created and they're generally pretty small and lightweight. I'll go through each one in a little bit of detail

## Contents

1. [Tidying Up Your Folder a Bit](#tidying-up-your-folder-a-bit)
2. [Forgot your Password? Here it is!](#forgot-your-password-here-it-is)
3. [Speedtest by... Me?](#speedtest-by-me)

## Tidying Up Your Folder a Bit

I often find that, when I'm backing up pictures or files from my phone (or any other pretty disorganised file system), I want to sort the files out a bit. When it comes to pictures, I want to be able to organise them by year as well. So, I built this little tool (it runs from the context menu so make sure to add it there if you're going to try this out).

Select whether you'd like to organise by date or file type (this is also useful for tidying up Downloads folders) and click OK and you'll have your files neatly organised :)

See the [file](reorganise_folder.py) to see how it works (vv simple and can be added to quite easily)

### Adding the Tool to Right-Click Context Menu

Using registry editor, locate `HKEY_CLASSES_ROOT\Directory\Background\shell\` and add a new key. Name it however you like (this will be what appears in the context menu). Then, add a new key to this key and call it `command`. Modify this command to read something like `"C:\path\to\your\pythonw.exe" "C:\path\to\this\script" "%V"`. The `"%V"` passes the directory to the script.

Try it out and add more categories to the script if you'd like! Or let me know if there are any you'd like added!

## Forgot your Password? Here it is!

> (and the password to every other network you've connected to)

[This script](password_getter.py) is a little nifty script that uses Windows' built-in network shell (`netsh`) to retrieve the information of any networks your device has previously connected to.

Hidden away in this information is the password you last used to log in to it! It isn't necessarily the actual password if it's been updated since then, but it's good to know you can get it if you've forgotten it!

## Speedtest by... Me?

Inspired by Speedtest by Ookla and the previous tool, I wanted to see if I could find out quickly what the latency and download speed of my network connection are like. Since I don't have my own server set up externally, I can't mimic the upload speed test (without using the `speedtest-cli` package which I wanted to steer clear from) so this is just latency and download speed. Fun!

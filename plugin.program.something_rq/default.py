import xbmc, xbmcgui, urllib.request, zipfile, os

BUILD_URL = "https://github.com/Epic-Diamond782/something-rq/tree/main/plugin.program.something_rq/mybuild.zip"
ZIP_PATH = xbmc.translatePath("special://temp/build.zip")
EXTRACT_PATH = xbmc.translatePath("special://home")

def download():
    urllib.request.urlretrieve(BUILD_URL, ZIP_PATH)

def extract():
    with zipfile.ZipFile(ZIP_PATH, 'r') as zip_ref:
        zip_ref.extractall(EXTRACT_PATH)

download()
extract()
xbmcgui.Dialog().ok("Done", "Build installed. Restart Kodi.")

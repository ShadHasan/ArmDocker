## Requirement

### Required: websocket-client
However, you can install directly because python is locked only via apt package. 
Hence, you need to create debian package. You need to install fpm.

FPM tools installation:
```
sudo apt update && sudo apt install ruby ruby-dev build-essential
sudo gem install fpm
sudo apt install python3-packaging
```

DEBIAN PACKAGE Creation
```
cd ~
mkdir debian
cd debian/
fpm -s python -t deb websocket-client

ls
python3-websocket-client_1.9.2_all.deb
```  

INSTALL DEBIAN PACKAGE and verify
```
sudo dpkg -i python3-websocket-client_1.9.2_all.deb


python3
Python 3.12.3 (main, Aug 31 2026, 10:18:26) [GCC 13.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import websocket
>>>

```

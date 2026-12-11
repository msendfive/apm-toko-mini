while ($true) {
    curl.exe -s -o NUL http://localhost:8000/produk
    curl.exe -s -o NUL http://localhost:8000/error
    if ((Get-Random -Maximum 4) -eq 0) {
        curl.exe -s -o NUL http://localhost:8000/lambat
    }
    Start-Sleep -Milliseconds 300
}
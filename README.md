# Zonely SFTPGo Workspace

Give collaborators access to the template workspace. The installer prepares SFTPGo and mounts the same directory that the Zonely editor uses.

[Windows ZIP](https://github.com/zonely-gen-tr/Zonely-SFTPGo/releases/latest/download/Zonely-SFTPGo-Windows.zip) · [Linux ZIP](https://github.com/zonely-gen-tr/Zonely-SFTPGo/releases/latest/download/Zonely-SFTPGo-Linux.zip) · [Checksums](SHA256SUMS.txt)

## Before you start

Use Docker Engine with Compose v2 on Linux or Docker Desktop in Linux container mode on Windows 10 or 11. On Windows Server, run the Linux installer inside a Linux VM.

Make the same `.premium2/sftp` directory available to PHP and the SFTPGo host. Use the absolute path when prompted. Share only the workspace. The SFTP port is 2022 and the management API binds to 127.0.0.1 on port 18089. See the [mount instructions](sftp/SETUP.txt).

## Installation

1. Download the archive for your operating system and extract it outside the public web directory.
2. Set `site` in `setup.json` to your actual domain, such as `example.com`. Omit the scheme, path and www prefix. Replace the example domain in the DNS instructions above with your domain.
3. On Windows, launch `Setup-Windows.cmd`. On Linux, run `bash setup-linux.sh` from the extracted directory.
4. Open Templates in Zonely, select SFTPGo and enter `api_key` from `connection/sftpgo.json`. Check the connection and save.

## Check your installation

Use a test account to upload a small template change. Confirm that it appears in the editor and that the account can access only its assigned workspace.

Keep the installation folder private. It contains generated keys and connection settings. Back it up before changing machines or updating the service.

## License

The [Zonely Software License](LICENSE) lets you install and privately customize this project for Zonely sites you operate. Resale, independent redistribution and reuse in unrelated products require written permission. Third-party components keep their own licenses.

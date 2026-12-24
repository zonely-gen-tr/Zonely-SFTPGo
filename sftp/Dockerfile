FROM drakkan/sftpgo:v2.8.0
ARG SFTP_UID=1000
ARG SFTP_GID=1000
USER root
RUN chown -R "$SFTP_UID:$SFTP_GID" /etc/sftpgo /var/lib/sftpgo /srv/sftpgo
USER ${SFTP_UID}:${SFTP_GID}

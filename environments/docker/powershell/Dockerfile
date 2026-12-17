FROM mcr.microsoft.com/powershell:lts-ubuntu-22.04@sha256:663a172849444279d8e7b50e19977b6e42380eae6856bdc8931ca08e2e03e92a

ARG SANDBOX_UID=1000
ARG SANDBOX_GID=1000

RUN apt-get update \
    && apt-get install --no-install-recommends --yes \
        ca-certificates curl dnsutils file git iproute2 iputils-ping less nano procps wget \
    && rm -rf /var/lib/apt/lists/*

RUN pwsh -NoLogo -NoProfile -Command "Install-PSResource -Name Pester -Version 5.7.1 -Scope AllUsers -TrustRepository -Quiet -ErrorAction Stop; Install-PSResource -Name PSScriptAnalyzer -Version 1.24.0 -Scope AllUsers -TrustRepository -Quiet -ErrorAction Stop"

RUN if ! getent group "${SANDBOX_GID}" >/dev/null; then groupadd --gid "${SANDBOX_GID}" sandbox; fi \
    && useradd --uid "${SANDBOX_UID}" --gid "${SANDBOX_GID}" --create-home --shell /usr/sbin/nologin sandbox \
    && mkdir /lab-data \
    && chown "${SANDBOX_UID}:${SANDBOX_GID}" /lab-data

ENV HOME=/home/sandbox \
    PSModulePath=/home/sandbox/.local/share/powershell/Modules:/workspace/powershell/modules:/opt/microsoft/powershell/7-lts/Modules:/usr/local/share/powershell/Modules:/usr/share/powershell/Modules
USER ${SANDBOX_UID}:${SANDBOX_GID}
WORKDIR /workspace/powershell/scripts
ENTRYPOINT ["sleep", "infinity"]

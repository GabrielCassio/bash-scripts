FROM mcr.microsoft.com/powershell:lts-ubuntu-22.04@sha256:663a172849444279d8e7b50e19977b6e42380eae6856bdc8931ca08e2e03e92a

RUN pwsh -NoLogo -NoProfile -Command "Install-PSResource -Name Pester -Version 5.7.1 -Scope AllUsers -TrustRepository -Quiet -ErrorAction Stop; Install-PSResource -Name PSScriptAnalyzer -Version 1.24.0 -Scope AllUsers -TrustRepository -Quiet -ErrorAction Stop"

RUN useradd --uid 10001 --create-home --shell /usr/sbin/nologin lab \
    && mkdir /lab-data \
    && chown 10001:10001 /lab-data

ENV HOME=/tmp
USER 10001:10001
WORKDIR /workspace
ENTRYPOINT ["sleep", "infinity"]

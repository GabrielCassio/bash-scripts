FROM debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e

ARG SANDBOX_UID=1000
ARG SANDBOX_GID=1000

RUN apt-get update \
    && apt-get install --no-install-recommends --yes \
        bats ca-certificates coreutils curl dnsutils file findutils gawk git grep \
        iproute2 iputils-ping less nano procps sed shellcheck shfmt tree util-linux wget \
    && rm -rf /var/lib/apt/lists/* \
    && if ! getent group "${SANDBOX_GID}" >/dev/null; then groupadd --gid "${SANDBOX_GID}" sandbox; fi \
    && useradd --uid "${SANDBOX_UID}" --gid "${SANDBOX_GID}" --create-home --shell /bin/bash sandbox \
    && mkdir /lab-data \
    && chown "${SANDBOX_UID}:${SANDBOX_GID}" /lab-data

ENV HOME=/home/sandbox
USER ${SANDBOX_UID}:${SANDBOX_GID}
WORKDIR /workspace/bash/scripts
ENTRYPOINT ["sleep", "infinity"]

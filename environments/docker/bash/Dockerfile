FROM debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e

RUN apt-get update \
    && apt-get install --no-install-recommends --yes bats ca-certificates passwd shellcheck shfmt \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 10001 lab \
    && useradd --uid 10001 --gid lab --no-create-home --shell /usr/sbin/nologin lab \
    && mkdir /lab-data \
    && chown 10001:10001 /lab-data

USER 10001:10001
WORKDIR /workspace
ENTRYPOINT ["sleep", "infinity"]

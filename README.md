# Swagger UI for TOS 7 (TerraMaster App Center package)

A TOS 7 **Docker application package** for
[Swagger UI](https://github.com/swagger-api/swagger-ui)
— an OpenAPI documentation viewer that renders an
OpenAPI (Swagger) description as interactive API
documentation — for TerraMaster NAS devices running
TOS 7.0+.

Single container, stateless, no external database.
Packaged from the official Swagger UI container
image, `swaggerapi/swagger-ui:v5.36.0`
(amd64 + arm64).

## License

Swagger UI is licensed under the **Apache-2.0**;
see `upstream-LICENSE.txt`.

## First run

Open the app from the TOS desktop and enter the URL
of an OpenAPI description in the top bar (the public
Petstore example is shown by default). Your browser
fetches the description directly, so the API server
must be reachable from the browser and allow
cross-origin requests (CORS). There is no login and
the connection is unencrypted HTTP, so use it only
on a trusted LAN and never expose it to the
internet. The first download is about 54 MB.

## Package contents

The submitted package
(`swagger-ui-fe2131art.tar.gz`, one per architecture)
contains `config.ini`, `docker-compose.yml`,
`swagger-ui-fe2131art.lang` and
`swagger-ui-fe2131art.svg`. Run
`python3 build_packages.py` to rebuild both
packages deterministically; the resulting sha256
values match the submitted release assets.

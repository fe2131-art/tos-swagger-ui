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

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network. Privacy policy URL: https://github.com/fe2131-art/tos-swagger-ui#privacy-policy

## Third-party API disclosure

Third-party API disclosure: this packaging adds no third-party API calls, analytics or telemetry of its own. Any external connections are made by the upstream application itself as part of its own features (such as integrations, notifications or update checks that the user configures or enables), sending only the data needed for those features to the destinations involved; see the upstream documentation linked above for details.

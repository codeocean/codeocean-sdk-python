CHANGELOG
=========

## 0.19.0 (2026-12-16)
- [#83](https://github.com/codeocean/codeocean-sdk-python/pull/83) feat: add space_id to send Space-ID header
- [#84](https://github.com/codeocean/codeocean-sdk-python/pull/84) fix: make codeocean.components an alias of codeocean.models.components

## 0.18.0 (2026-11-23)
- [#81](https://github.com/codeocean/codeocean-sdk-python/pull/81) feat: add agent_session_id to send Agent-Session-Id header

## 0.17.0 (2026-09-09)
- [#75](https://github.com/codeocean/codeocean-sdk-python/pull/75) feat: add public release capsule/pipeline API
- **Minimum Code Ocean platform version updated to `4.8.0`.**

## 0.16.0 (2026-06-08)
- [#71](https://github.com/codeocean/codeocean-sdk-python/pull/71) feat: add Git sync support for capsules and pipelines
- **Minimum Code Ocean platform version updated to `4.6.0`.**

## 0.15.0 (2026-04-10)
- [#69](https://github.com/codeocean/codeocean-sdk-python/pull/69) feat: Code Ocean version 4.3 functionality
- [#68](https://github.com/codeocean/codeocean-sdk-python/pull/68) feat: add get_permissions method for capsules, pipelines, data assets
- **Minimum Code Ocean platform version updated to `4.3.0`.**  

## 0.14.0 (2026-01-29)
- [#66](https://github.com/codeocean/codeocean-sdk-python/pull/66) feat: Code Ocean version 4.2 functionality
- **Minimum Code Ocean platform version updated to `4.2.0`.**  

## 0.13.0 (2026-01-23)
- [#64](https://github.com/codeocean/codeocean-sdk-python/pull/64) feat: Code Ocean version 4.1 functionality
- **Minimum Code Ocean platform version updated to `4.1.0`.**  

## 0.12.0 (2025-10-20)
- [#61](https://github.com/codeocean/codeocean-sdk-python/pull/61) feat: add search_pipelines method

## 0.11.0 (2025-10-07)
- [#55](https://github.com/codeocean/codeocean-sdk-python/pull/55) feat: Code Ocean version 4.0 functionality
- **Minimum Code Ocean platform version updated to `4.0.0`.** 

## 0.10.0 (2025-09-01)
- [#54](https://github.com/codeocean/codeocean-sdk-python/pull/54) feat: Code Ocean version 3.9 functionality
- **Minimum Code Ocean platform version updated to `3.9.0`.** 

## 0.9.1 (2025-08-29)
- [#56](https://github.com/codeocean/codeocean-sdk-python/pull/56) fix: update query description in search APIs

## 0.9.0 (2025-08-05)
- [#47](https://github.com/codeocean/codeocean-sdk-python/pull/47) feat: add error handling

## 0.8.0 (2025-07-11)
- [#50](https://github.com/codeocean/codeocean-sdk-python/pull/50) feat: Add Min-Server-Version header support
- [#49](https://github.com/codeocean/codeocean-sdk-python/pull/49) feat: Identify AI agents in API requests

## 0.7.0 (2025-06-24)
- [#46](https://github.com/codeocean/codeocean-sdk-python/pull/46) feat: Add API documentation

## 0.6.0 (2025-06-03)
- [#44](https://github.com/codeocean/codeocean-sdk-python/pull/44) feat: support for nextflow_profiles in data assets and computations
- [#43](https://github.com/codeocean/codeocean-sdk-python/pull/43) fix: updates .gitignore to exclude .env
- **Minimum Code Ocean platform version updated to `3.6.0`.** 

## 0.5.0 (2025-03-03)
- [#38](https://github.com/codeocean/codeocean-sdk-python/pull/38) feat: add update_permissions function for capsules 

## 0.4.0 (2025-02-28)
- [#35](https://github.com/codeocean/codeocean-sdk-python/pull/35) feat: Code Ocean Version 3.2 updates 
- **Minimum Code Ocean platform version updated to `3.2.0`.**  

## 0.3.2 (2025-02-21)
- [#33](https://github.com/codeocean/codeocean-sdk-python/pull/33) feat: add iterator function for search capsule API

## 0.3.1 (2025-01-30)
- [#31](https://github.com/codeocean/codeocean-sdk-python/pull/31) fix: set fields as optional fields according to openapi spec
- [#30](https://github.com/codeocean/codeocean-sdk-python/pull/30) fix: make all DataAssetUpdateParams fields optional
- [#29](https://github.com/codeocean/codeocean-sdk-python/pull/29) Add SDK compatibility details

## 0.3.0 (2025-01-07)

- [#25](https://github.com/codeocean/codeocean-sdk-python/pull/25) feat: Add support for Python 3.13
- [#24](https://github.com/codeocean/codeocean-sdk-python/pull/24) feat: Paginated data asset search
- [#22](https://github.com/codeocean/codeocean-sdk-python/pull/22) feat: add support for rename computation API
- [#21](https://github.com/codeocean/codeocean-sdk-python/pull/21) feat: Code Ocean Version 3.1 updates
- [#18](https://github.com/codeocean/codeocean-sdk-python/pull/18) feat: Combined data asset
- [#16](https://github.com/codeocean/codeocean-sdk-python/pull/16) fix: revert default number of retries to 0
- **Minimum Code Ocean platform version updated to `3.1.0`.**  

## 0.2.0 (2024-10-21)

- [#15](https://github.com/codeocean/codeocean-sdk-python/pull/15) feat: Add option for custom retries

## 0.1.7 (2024-10-17)

- [#14](https://github.com/codeocean/codeocean-sdk-python/pull/14) feat: Add an optional timeout parameter to polling while loops

## 0.1.6 (2024-10-15)

- [#13](https://github.com/codeocean/codeocean-sdk-python/pull/13) feat: makes polling interval configurable

## 0.1.5 (2024-08-08)

- [#10](https://github.com/codeocean/codeocean-sdk-python/pull/10) fix: Provenance optional fields

## 0.1.4 (2024-08-02)

- Add support for Python >= 3.9

## 0.1.3 (2024-07-09)

- [#8](https://github.com/codeocean/codeocean-sdk-python/pull/8) fix: add TCPKeepAlive to client requests
- [#6](https://github.com/codeocean/codeocean-sdk-python/pull/6) feat: Add ResultsInfo to DataAssetParams
- [#5](https://github.com/codeocean/codeocean-sdk-python/pull/5) fix: SourceBucket optional fields
- [#3](https://github.com/codeocean/codeocean-sdk-python/pull/3) feat: Add external field to SourceBucket

## 0.1.2 (2024-03-20)

- Fix minimum required Pyhton version (3.11)

## 0.1.0 (2024-03-18)

Initial version

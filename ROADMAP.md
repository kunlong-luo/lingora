# Curriculum roadmap

60 scenes, six volumes, ten scenes per volume. Each volume is delivered as a single ten-page visual PDF (five manually duplexed A4 sheets) plus a separate companion PDF and audio bundle. The following scene numbering is stable.

## Volume 01 — Home & Daily Life

- EN-001 Bedroom
- EN-002 Living room
- EN-003 Kitchen
- EN-004 Dining room
- EN-005 Bathroom
- EN-006 Balcony
- EN-007 Home office
- EN-008 Laundry area
- EN-009 Wardrobe
- EN-010 Garden

## Volume 02 — Transport & Travel

- EN-011 Train carriage
- EN-012 Railway station
- EN-013 Underground
- EN-014 Bus
- EN-015 Bus stop
- EN-016 Airport
- EN-017 Aircraft cabin
- EN-018 Taxi
- EN-019 Car interior
- EN-020 City street

## Volume 03 — Shopping & Dining

- EN-021 Fast-food restaurant
- EN-022 Chinese restaurant
- EN-023 Western restaurant
- EN-024 Coffee shop
- EN-025 Supermarket
- EN-026 Fruit shop
- EN-027 Food market
- EN-028 Clothes shop
- EN-029 Shopping centre
- EN-030 Convenience store

## Volume 04 — Work & Study

- EN-031 Office
- EN-032 Meeting room
- EN-033 Developer workspace
- EN-034 Server room
- EN-035 Job interview
- EN-036 Reception
- EN-037 Break room
- EN-038 Library
- EN-039 Classroom
- EN-040 Factory workshop

## Volume 05 — Outdoor & Leisure

- EN-041 Park
- EN-042 Gym
- EN-043 Swimming pool
- EN-044 Basketball court
- EN-045 Beach
- EN-046 Hiking trail
- EN-047 Countryside
- EN-048 Cinema
- EN-049 Zoo
- EN-050 Campsite

## Volume 06 — Social & Practical Life

- EN-051 Hospital
- EN-052 Pharmacy
- EN-053 Bank
- EN-054 Hotel
- EN-055 Barber's shop
- EN-056 Post office
- EN-057 Repair shop
- EN-058 Mobile phone shop
- EN-059 Birthday party
- EN-060 Dinner with friends

## Milestones
- Import legacy assets and verify checksums, source/template and acceptance evidence.
- Validate a natural British English audio pilot before producing 300 tracks.
- Backfill missing companion materials for Volumes 01–02.
- Produce and review Volumes 04–06.
- Perform whole-curriculum QA and publish only approved assets.

## Current engineering milestone
Portable renderer v1 and three seed scenes EN-028–030 are verified. Complete direct binary import and source recovery for EN-001–027; use the renderer and preflight for future volumes. Deliver through GitHub, keep generated binaries immutable and avoid unnecessary duplicate history. See PROGRESS.md for the next concrete task.

## Concurrent delivery
Follow [workstream board](docs/WORKSTREAMS.md) for independent visual, audio, companion and recovery tasks. Preserve common QA gates; independent work does not wait for unrelated blockers.

Detailed dependency register, volume delivery and conditional schedule: [COMPLETION-PLAN.md](docs/COMPLETION-PLAN.md). No scope expansion before v1.

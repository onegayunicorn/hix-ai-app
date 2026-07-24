# HIX AI App: Service Node Deployment Schedule

12-week, 5-phase rollout of the 28 HIX Service Nodes (R01-R28).
Coherence gate: >= 80% between every phase.

| Phase | Weeks | Focus | Milestone |
|---|---|---|---|
| 1 Planning | 1-2 | Arch & capacity | R01-R28 mapping frozen |
| 2 Procurement | 3-5 | IR hardware | POs issued |
| 3 Installation | 6-8 | Node provisioning | R01-R10 online |
| 4 Integration | 9-10 | API + i18n | 28/28 routes active |
| 5 Rollout | 11-12 | Prod + telemetry | 78/78 assets indexed |

## Suppliers (Phase 2)

- Shenzhen Hurryup Technology (ESP32-S3, IR emitters)
- Shenzhen Yonglisheng Electronics (TSOP receivers)
- Shenzhen Xingran Electronics (cables, housings)

## Risk Mitigation

- Coherence < 80%: pause next batch.
- Supply delays: dual-source Dongguan + Shenzhen.
- Route regressions: scripts/test_routes.py pre-prod gate.

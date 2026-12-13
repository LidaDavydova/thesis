# Task Spec: recommendation-provenance-fix

## Metadata
- Task ID: recommendation-provenance-fix
- Created: 2026-11-27T11:19:50+00:00
- Repo root: /home/hedg/Documents/thesis_template
- Working directory at init: /home/hedg/Documents/thesis_template

## Guidance sources
- AGENTS.md (repo-task-proof-loop workflow)
- pilot/benchmark/docs/building.md (recommendation collection pipeline)
- pilot/benchmark/mbpp/perturbations.json (documented perturbations)
- pilot/benchmark/mbpp/recommendations_raw.jsonl (archived model samples)

## Original task statement
Зафиксировать провенанс рекомендаций: отделить source=model от source=perturbed_model, отметить T08 mismatch; обновить документацию и отчёт; попытаться заменить пертурбации дополнительными сэмплами/задачами/моделью; если замена невозможна — документировать ограничение и исключить T05/T13/T16/T18 (и T08 при невалидности) из sensitivity analysis; пересобрать/дополнительно сэмплировать и закоммитить.

## Acceptance criteria
- AC1: Провенанс отделён и зафиксирован в данных: для каждой задачи `recommendation.source` принимает значение `"model"` (подлинные выходы модели) или `"perturbed_model"` (синтетические пертурбации); T05, T13, T16, T18 имеют `source="perturbed_model"` и `flags.model_seeded=true`; все остальные — `source="model"`.
- AC2: T08 mismatch задокументирован в данных и документации: в `pilot/benchmark/mbpp/perturbations.json` или отдельном артефакте провенанса зафиксировано, что raw prompt для T08 содержит код без `2 * B[i - 1]`, несовпадающий с текущим `tasks/T08.json`; в документации отмечено, что рекомендация T08 требует пересборки.
- AC3: Документация обновлена: `pilot/benchmark/docs/building.md` явно разделяет подлинные ошибки модели (T04, T06, T07, T09, T11) и синтетические пертурбации (T05, T13, T16, T18); упоминается проблема T08.
- AC4: Отчёт `llm_recommendations_report.md` обновлён: содержит раздел о провенансе четырёх неверных рекомендаций, перечисляет подлинные ошибки и пертурбации, отмечает T08 mismatch.
- AC5: `perturbations.json` обновлён: rationale для T05 исправлен (сырые данные показывают line 4, а не «guarded body»); добавлена запись о T08 mismatch или отдельный флаг.
- AC6: Попытка замены пертурбаций выполнена и задокументирована: либо найдены подлинные ошибки через дополнительные сэмплы/новые задачи/другую модель, либо в документации явно указано, что замена невозможна при текущем замороженном Qwen3-8B (все 15 сэмплов для T05/T13/T16/T18 правильные).
- AC7: Sensitivity analysis задокументирована: в документации или отчёте указано, что T05, T13, T16, T18 (и T08 при невалидности) исключаются из основного анализа как синтетические/непровенансные.
- AC8: Изменения закоммичены в git с осмысленным сообщением.

## Constraints
- Не менять замороженные сырые данные `recommendations_raw.jsonl` (архив).
- Не менять task files для задач, не затронутых провенансом.
- Сохранить баланс 9 correct / 9 incorrect в `recommendations_selection.json`, если замена невозможна.
- Не запускать модель без явного доступа к endpoint; попытка замены может быть документирована как невыполнимая.

## Non-goals
- Полная пересборка бенчмарка с новыми MBPP-задачами (только фиксация провенанса и документации).
- Запуск llama-server или внешней модели для сбора новых сэмплов (если endpoint недоступен — задокументировать).
- Изменение design.json или condition assignment.

## Verification plan
- Build: `python -m pilot.app.seed --check-only` (валидация task files)
- Unit tests: нет специфичных тестов для провенанса; проверка через seed check
- Integration tests: seed check покрывает schema и flags
- Lint: не применимо (JSON/MD изменения)
- Manual checks: 
  - grep `source` во всех task files — убедиться в корректных значениях
  - grep T05/T13/T16/T18 в документации — проверить разделение model vs perturbed
  - grep T08 mismatch в документации и perturbations.json
  - git log — убедиться в коммите

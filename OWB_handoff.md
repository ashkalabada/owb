# Fallout: Old World Blues (EU5 1.4.1) — документ для переноса в новый чат

Обновлён 11 ноября 2026, версия мода 0.26.x (этапы 1–35).

Автор: Вадим (отвечать по-русски; идентификаторы и код на английском). Мод: тотальная конверсия EU5, старт 2163.1.1, регион — Калифорния/Невада/Аризона (регионы `west_coast_region` и `aridoamerica_region`). Работаем этапами, после каждого этапа — проверка в игре и лог.

## Как работать с Вадимом

- Присылать **только изменённые файлы** в zip (`OWB_stageNN_patch.zip`, внутри папка `OWB/`, содержимое кладётся в корень мода). Не собирать полный архив: из-за этого однажды затёрлись его правки (`07_cities_and_buildings.txt`). Версия в `.metadata/metadata.json` растёт с каждым патчем.
- Его файлы, которых нет в патчах и которые нельзя затирать: `07_cities_and_buildings.txt` (города, `rank = town`), `location_ranks/00_default.txt`, `town_setups/00_default.txt` (его правки). Всё, что он правит сам, при пересылке брать из его загрузки.
- Если замечена ошибка в уже выданном файле, сначала сказать и спросить, потом править (его постоянная просьба). Новые правки по его запросам вносить сразу.
- Не гадать с синтаксисом: если формат неизвестен, просить образец из ванили/`effects.log`/`modifiers.log` или команду PowerShell для поиска по папке `game`. Ошибки смотрим в логе (`Unknown effect ...`).
- Кодировки: файлы в `main_menu/setup/1337/` — UTF-8 **без** BOM; остальное (common, events, setup/countries, localization) — UTF-8 **с** BOM; JSON без BOM.
- Локализации прилагательных религий и групп (`<ключ>_adj`) добавлены (формат ключа выведен по аналогии; если игра ругается, уточнить по логу).
- Образцы из ванили он присылает быстро; он устал от гадания, так что давать готовые команды поиска.

## Структура мода (OWB/)

- `.metadata/metadata.json` — id `fallout_owb_mod`, `supported_game_version = "1.4.*"`.
- `main_menu/common/bookmarks/00_bookmarks.txt` — `bookmark_1337`, старт 2163.1.1, конец 2300.12.31, `setup_folder = "setup/1337"`.
- `main_menu/setup/1337/`:
  - `02_core.txt` (места рождения институтов), `04_dynasties.txt`, `05_characters.txt`, `10_countries.txt` (13 стран со шкалами ценностей).
  - `06_pops.txt` генерируется скриптом `make_pops.py` из ванильного файла, в патчи не входит.
  - `07_cities_and_buildings.txt` — файл Вадима.
  - Заглушки `# Intentionally empty` вместо ванильных файлов, ссылавшихся на страны: 03, 11, 12, 13, 15, 16, 18, 20, 23, 24, 25, 26, 27.
- `main_menu/localization/{english,russian}/fallout_l_*.yml` — вся локализация.
- `in_game/setup/countries/00_fallout_countries.txt` — теги (цвет, культура, религия).
- `in_game/common/`: `age`, `culture_groups`, `cultures`, `languages`, `language_families`, `religion_groups`, `religions`, `societal_values/00_default.txt`, `situations/` (2 ситуации), `biases/03_owb_opinion_trust.txt` (наши модификаторы мнения и доверия).
- `in_game/events/`: `flavor_owb.txt` (основание Арройо, Брокен-Хиллс, Реддинга, Гекко), `owb_migration.txt` (Великое переселение, ~65 событий).

## Страны (тег — столица — культура — религия — правление)

- NCR fish_lake vault15_culture republicanism_faith: республика, republic_4_year_terms.
- WBOS tachi western_bos_culture isolationism_faith: теократия, theocratic_elective.
- JNK kawaiisu ncr_culture corporatocracy_faith: республика, oligarchic_elective.
- HUB kitanemuk ncr_culture corporatocracy_faith: республика, bank_selection (+banking_country).
- MOB yaanga socal_culture neutrality_faith: республика, veche_selection (+veche_republic).
- DGLW kumeyaay ghoul_culture ghoul_identity_faith: республика, veche_selection (+veche_republic).
- ENCL pimuu_nga enclave_culture american_patriotism_faith: монархия, cognatic_primogeniture.
- UNI (Единство Мастера, орда) gashowu supermutant_culture unity_faith.
- NEC (Некрополис) hometwoli ghoul_culture ghoul_identity_faith: республика, oligarchic_elective.
- WST (служебная) maaselka: исполнитель событий основания (`c:WST = { trigger_event_non_silently = ... }`).
- VCY (Город Убежища) sawawaktodo vault_culture american_patriotism_faith: республика, oligarchic_elective. Со старта.
- RNO (Нью-Рино) toedokado nevada_culture neutrality_faith: республика, oligarchic_elective. Со старта. Бывший тег NRO занят в ваниле (Noro).
- SHY (Ши) awaswas (+ chochenyo) chinese_culture chinese_mentality_faith: монархия, cognatic_primogeniture. Со старта.
- Создаются событиями из WST (динамические теги, названия `ARROYO`, `BROKEN_HILLS`, `REDDING`, `GECKO` и `*_ADJ`):
  - Арройо (`etnemitane`), 2167, племя; вождь `arroyo_chief`; культура arroyo_culture, totemism_faith.
  - Брокен-Хиллс (`waitikka`), 2185, республика/peasant_elective; Маркус Хасгес (2155, мутант).
  - Реддинг (`yahi`), 2230, республика/republic_4_year_terms; Аскорти Ванаминго (2198).
  - Гекко (`winnemucca`), 2235, республика/peasant_elective; Гарольд Боб (2072, гуль).
- Теги NRO, SHI, VLT, SFC заняты в ваниле (`in_game/setup/countries/*.txt`); при коллизии игра берёт культурное определение и правителя из ваниль, а наши названия остаются. Новые теги проверять поиском по этой папке.

## Культуры и религии

- Группы культур: `core_region_group` («Основной регион», он же «Пустошная» в записях Вадима), `brotherhood_group`, `pre_war_american_group`, `mutant_group`, `west_coast_tribes_group`, `asian_group`.
- Культуры: western_bos, vault15, ncr, socal, enclave, supermutant, ghoul, arroyo, nevada, north_california, vault, chinese. Языки: wasteland_english, brotherhood, legion (пока не используется), pre_war_american, chinese. Имена китайской культуры частично временные (Вадим пришлёт свои).
- Религии (группы): brotherhood_code (technofascism, expeditionism, isolationism), supremacy (unity, mutant_identity, ghoul_identity; `culture_locked = yes`, `conversion_resistance = 1`), pax_romana (etatism, militarism, mars_cult), tribalism (mexican_beliefs, wasteland_animism, blood_ties, technofetishism, totemism), old_world (mexicanism, republicanism, american_patriotism, chinese_mentality, hubology), new_world (corporatocracy, neutrality, technocracy), raider (banditry, technoraiding, wasteland_rock).
- 14 шкал ценностей: ключи ванильные, названия переделаны (Государственность/Неподконтрольность и т. д.), эпохи у переделанных шкал убраны. Начальные значения стран в `10_countries.txt`, источник — таблица Вадима (`societal_values_start.xlsx`). Левый полюс = минус: centralization (Государственность), traditionalist (Традиции), spiritualist (Фанатизм), aristocracy (Эксклюзивность), serfdom (Эксплуатация), mercantilism (Планирование), belligerent (Воинственность), quality (Качество), offensive (Наступление), land (Реставрация), capital_economy (Денежный стандарт), individualism (Индивидуализм), outward (Открытость), mysticism (Сакрализм).

## Ситуации и события

**settlement_of_the_wastelands** — постоянный контейнер; каждый месяц проверяет год и шлёт WST события основания (`owb_flavor.1–4`, у каждого `fire_only_once` и проверка, что локация никому не принадлежит).

**great_mutant_migration** — переменная `owb_migration_stage` на UNI, шаги на нечётных тиках (раз в 2 месяца). Маршрут: gashowu → pitkachi → koyeti → hometwoli (падение Некрополиса) → tulumni → ineseno → ventureno → vanyume → taaqtam → iviatim → halchidoma. События шагов 1–13 (`owb_migration.1–13`); на шаге 13 орда исчезает (`abandon_location`), страховка в `on_ended`.

Цепочки по странам (все с выбором, потерями, сдвигом шкал, флагами):
- **БС (WBOS):** 101 (бункер или кампания), 111 (вылазки или большая кампания, только после кампании), 112 (раскопки Собора), 113 (набор, только после большой кампании). Флаги `owb_bos_path` (1/2), `owb_bos_campaign` (1 вылазки / 2 большая), `owb_bos_chapters_unlocked`.
- **Могильник (MOB):** 120 (вести), 102 (оборона всех банд или каждый район за себя), 130 (резня), 131 (армия увязла), 132 (группировки изолируются), 133 (битва: наёмники/мобилизация/Орден), 134 (совместное исследование с БС). Флаги `owb_mob_defended`, `owb_mob_fell`, `owb_mob_wants_ncr`, `owb_mob_reluctant_ncr`, `owb_mob_order_defense`. Вариант «Орден» требует `owb_bos_campaign = 2`.
- **Хаб (HUB):** 121, 103, 140–145 по тому же шаблону (с торговой спецификой, 145 — договор с БС). Флаги `owb_hub_*`, включая `owb_hub_bos_contract`.
- **Джанктаун (JNK):** 104 (стены/атаки на колонны/городская полиция), 151, 152 (информационные).
- **Некрополис (NEC):** 105 — только информационное, контента намеренно нет (его падение запускает лорные сюжеты).
- **Беженцы-гули:** 160 для DGLW, HUB, JNK, MOB, NCR (вариант отказа отложен до переделки законов). Миграция гулей из Некрополиса идёт в 11 локаций, `amount` в тысячах.
- **Новости региона:** 180 (Лост-Хиллс), 181 (падение Некрополиса, для WBOS и ENCL), 182/183 (Могильник выстоял/пал), 184/185 (Хаб), 186 (Джанктаун), эпилог 170 «Война...». Рассылка идёт через `region:west_coast_region` и `region:aridoamerica_region`.

## Подтверждённый синтаксис и находки

- `add_migration = { from_location = location:X to_location = location:Y culture = culture:C months = N amount = A }`; **amount в тысячах**.
- `create_country_from_location` требует владельца: сначала `change_location_owner = root`, затем создание (`set_new_ruler = character:X`, `change_government_type = government_type:Y`, `change_heir_selection = heir_selection:Z`, `change_country_name/adjective/color`, `save_scope_as`). Цвета из названных `map_*`.
- `abandon_location = location:X` — единственный способ сделать локацию ничейной.
- `add_pop = { type = pop_type:T size = 0.040 culture = culture:C religion = religion:R literacy = 0.1 }` (в области локации); `every_pop = { limit = {...} add_pop_size = { value = pop_size multiply = -0.1 } }`. Размеры в тысячах. Типы попов: nobles, clergy, burghers, laborers, soldiers, peasants, tribesmen, slaves.
- Шкалы: `change_societal_value = { type = X value = societal_value_<tiny|minor|(пусто)|large|huge|ultimate>_move_to_<left|right> }` = ±2/5/10/20/33/50.
- Опции событий: `ai_chance = { factor = N }`, `historical_option = yes`, `trigger = { ... }` внутри `option`. `random_list = { 35 = { ... } 65 = { ... } }`.
- Награды: `add_prestige = prestige_<weak|mild|severe|extreme|ultimate|radical>_<bonus|penalty>` (±5/10/15/20/50/100); так же `stability_*`, `political_influence_*`, `research_progress_*`; `change_gold_effect = { scale = -10 }` (отрицательный scale работает); `add_stability`, `add_political_influence`, `add_republican_tradition = -10` (аналог легитимности у республик), `add_research_progress` не вызывали ошибок в логах.
- Дипломатия: `add_favors = { target = c:X value = 10 }` (в области страны; эффекта `add_favor` нет); мнение `c:X = { add_opinion = { modifier = M target = ROOT } }`; **доверие** `c:X = { add_trust_equilibrium = { modifier = T target = ROOT } }` (`add_trust` в 1.4 не существует). Модификаторы мнения (value, yearly_decay) и доверия (value, yearly_gain, years, min, max) лежат в `in_game/common/biases/03_owb_opinion_trust.txt`; не называть файл как ванильный, иначе он его заменит.
- Урон: здания `ordered_buildings_in_location = { order_by = building_level max = { value = 1 add = { value = num_buildings divide = 10 } } location = { destroy_building = prev } }`, юниты `every_unit_in_location = { damage_unit_percent = { 0.3 0.5 } damage_unit_morale_percent = { 0.3 0.5 } }` (в области локации).
- Цвета культур, языков и семей языков: `color = rgb { r g b }` (или названный `map_*`, HSV тоже допустим).
- Региональная рассылка: `region:west_coast_region = { every_country_with_capital_in_geography = { limit = { NOT = { tag = X } } trigger_event_non_silently = ... } }`.
- Ситуации: `can_start`, `outcome`, `on_start`, `on_monthly`, `on_ended`; переменные `set_variable`, `change_variable`, `var:X`, `has_variable`.
- Старт-файл `setup/1337` аддитивен: чтобы убрать ванильные записи, нужен файл с тем же именем.
- Страны в `10_countries.txt`: `own_control_core`, `include = "<шаблон>"`, `include = "expl_northwestern_america"` (иначе «does not know its capital»), `government = { 14 шкал, type, heir_selection, ruler = random }`, `capital`.
- Локации: `rank = town`, `town_setup = californian_town` в `07_cities_and_buildings.txt`; сельские локации сбрасывают горожан в рабочих и крестьян (и меняют состав культур/религий) при старте.

## Грабли

- **`fire_only_once` у события, идущего многим странам**, срабатывает только для первой (у нас — НКР). В событиях, которые идут нескольким странам, не использовать.
- **Теги и ванильные файлы:** см. коллизии выше.
- **Архивы:** не присылать полный мод и не включать заглушки поверх файлов Вадима.
- **Персонажи с будущим годом рождения** (правители с отрицательным возрастом) живут и правят, но выглядят детьми (проверено Вадимом); для нас не проблема. Долгожительность гулей и мутантов (Гарольд Боб, 2072) остаётся открытым вопросом.
- Крестьянская республика (`peasant_elective`) работает без реформы (проверено).
- Дата основания Брокен-Хиллс считается по году, а не по лету.

## Открытые вопросы и планы

1. **Рост населения:** модификатор роста/замедления роста (в ранге `rural_settlement` есть `local_population_growth = 0.004`); нужен образец применения к локации/стране. Арройо за 70 лет не должен вырасти до тысячи.
2. **НКР 2186:** переименование и объединение (Вадим пока пишет концепт руками). Флаги `owb_*_wants_ncr`, `owb_*_reluctant_ncr` ждут содержания.
3. **Ситуация войны с рейдерами:** Вадим пишет концепт.
4. **Оформление:** окно ситуации (пустое, нужен GUI), флаги и гербы, названия остальных локаций, ошибки локализации.
5. **Законы:** после переработки добавить вариант отказа беженцам (событие 160) и т. п.
6. **Отложенное** (`OWB_deferred.md`): рынок Джанктауна, соглашение оружейников с БС (135), контент договора Хаба с БС, события беженцев для Реддинга/Брокен-Хиллс/Гекко, имена китайской культуры, классы-заглушки Ши/залива/Брокен-Хиллс, значения шкал.
7. **Остальное:** дерево достижений (Вадим придумывает сам) и перепривязка институтов (сейчас ванильные feudalism/legalism/meritocracy; эпохи 2150/2186/2230/2253, age_5/6 отодвинуты на 3000/3100); рынки и здания (03 заглушен, `prices/special_construction_demands` переделать после ресурсов); состав населения (солдаты без работы падают в крестьян); продолжение пути орды за Колорадо и раскол на 2–3 государства; религия мутантов; Клэмат, Ден, Модок, Наварро не добавлены (лор требует разработки).

## Что приложить к новому чату

Этот файл, последний полный `OWB_stageNN` или текущую папку мода, `make_pops.py`, `OWB_deferred.md`, таблицу `societal_values_start_1.xlsx`. Дальше по запросу Вадима присылаем образцы из ванили.

# Внешний предпросмотр АРПЕЛ

Актуально 21.09.2026: версия 10 успешно опубликована. SHA `be635287784bb28dc816c3d3c13836f66bb13eb2`; Version `appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_7dd7cf309bc88191b59bdfc19cab132f`; Deployment `appgdep_6ab1845d12888191a9f616a69be1f7a3`; URL https://arpel-preview.kintoppdemo805.chatgpt.site . Новое фото Hero/экстерьера, уточнённое описание, согласованная заглушка интерьера. Архив `BACKUPS/2026-09-21-approved-photo-placeholder.tar.gz`, 27 файлов, загружен и принят Sites (archive-backed). При открытии успешно отработал Sites site-workflow 0.1.70, но перед публикацией каталог плагина исчез; поиск в plugins не нашёл скрипт. Push выполнен через `tools/publish_source_fallback.mjs`: секрет только в скрытом stdin и окружении дочернего Git, проверка совпадения HEAD и remote, без force push. При следующих публикациях сначала использовать актуальный bundled Sites workflow, если доступен.

Хостинг: Sites. Доступ: public (любой с URL), по запросу пользователя показать сайт на телефоне и Виктору в другой стране. Только содержимое сайта, без переписок и архивов.

Проект: appgprj_6aa69379a8488191bbdcbcb5d86760f9.
Версия 1: appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_6a50c33ee77c8191bc8f5c05fac751a5.
Публикация: appgdep_6aa697b4171c8191b9a0b08d729bf3a6.
Исходная ревизия: bae9cb95d34fea65655eff11b71f471bfa583faa.

Конфигурация: site/.openai/hosting.json. Повторно create_site не вызывать.
В site/.git создан отдельный репозиторий публикации, содержащий только index.html, assets и конфигурацию. Общий репозиторий АРПЕЛ продолжает хранить историю проекта; при будущих изменениях сайта фиксировать их также в репозитории site перед загрузкой.
Исходники редактировать в site/index.html и site/assets. site/dist — производная копия для публикации, НЕ редактировать вручную. Перед следующей публикацией пересобрать dist из этих файлов; не включать .git, архивы и документацию в публичный каталог.
Архив первой версии: BACKUPS/arpel-hosting.tar.gz. Стандартный упаковщик не завершился в Windows; архив создан через Python tarfile из dist и конфигурации, проверен и принят Sites.
Remote: https://git.chatgpt-team.site/8b6ae128-b2ae-4d1a-9d72-eff74dbc58a0/appgprj_6aa69379a8488191bbdcbcb5d86760f9.git, ветка main. Учетные данные не сохранялись; при необходимости получить новые через Sites.
Квиз остаётся демонстрационным. Публикация не подключает приём заявок автоматически.

Статус: succeeded. URL: https://arpel-preview.kintoppdemo805.chatgpt.site .


Версия 2 (succeeded 13.09.2026): appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_ce3b9e2d821881918270e4e053679990. Deployment appgdep_6aa6a944c7488191be74ff63fa7521dc. SHA cc05a34d886bc431087666c3e96efdb6be7968bf. Архив BACKUPS/arpel-client-corrections.tar.gz. Медиа остались прежними, устранены замечания интерфейса; генерация отдельно не завершена.

Версия 3 — Hero video (succeeded 13.09.2026): appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_1fec2c6723648191ba5d6d39cd167587. Deployment appgdep_6aa6eee2e2f88191a8435be3bb16950b. SHA bbc91bf120fed9d14f225abad0e168d0684d5264. URL прежний. Локальная загрузка архива не прошла (ошибка files API), поэтому использован source build fallback: dist теперь также отслеживается в отдельном site/.git. По-прежнему редактировать исходные index.html/assets, затем копировать в dist и включать актуальный dist в коммит site. Публичное содержимое — только сайт и его ресурсы.
Версия 4 (succeeded 13.09.2026): сравнение 16:9 и фирменный логотип в строке «Аренда». SHA 533162d1c804b5c924657315ca00f177bb384120. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_a9366907150481918e1fa153ba72e4a5. Deployment appgdep_6aa6f37be0008191adf506cd106358c7. Публикация из Git/dist, URL прежний.
Версия 5 (succeeded 13.09.2026): видео монтажа, склад с приближением 3,5%, новые фото автоматики/услуг. SHA b94c5426d819d1c89ef1f38ccab46abaa7817261. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_4db0cf746cc881918743037383db72f6. Deployment appgdep_6aa6fa955c688191b18b9988f460aa52. URL прежний, публикация из Git/dist.
Версия 6 (succeeded 14.09.2026): фон услуг и скорость склада. SHA 316705f3c432be52b0744e2253ffa170820ea548. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_d8b42637720c819195fde67fb809300f. Deployment appgdep_6aa7c1e9bd00819184a9ab7ed0305c8b. URL прежний.
Версия 7 succeeded 14.09.2026. SHA b795cedf61a691381f7971d28b7f84a3547eaacf. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_8f719302b91c8191aa89bc3bbf25bd8b. Deployment appgdep_6aa7cfedb0a081919405bca015649199. URL прежний.

Версия 8 succeeded 14.09.2026. SHA 8edf442eb719273717ce01827cdc0c902fe15fac. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_e49928f274b081918e7e96a301d2933a. Deployment appgdep_6aa7d4a360e881919e84c24ec00758d7. Видео в шагах и интерактивная карта. URL прежний.

17.09.2026: локальная ревизия первого прохода правок Виктора 12ac8c1, перед ней checkpoint 57c07bd. Готовый проверенный архив BACKUPS/2026-09-17-viktor-content.tar.gz (10 301 530 байт), стандартный Windows helper не выполнился из-за bash; архив подготовлен Python tarfile. Получение source credential пока не проходит: три ошибки транспорта Sites. Push/save/deploy не выполнены; публичная версия пока 8. Для продолжения получить credential, push текущего HEAD, затем save/deploy; не создавать новый Site.

Уточнение: полный SHA 12ac8c18f5f6e15a8d0739d600b20228d23617ef. Четвёртая попытка credential также не прошла. Локальный preview не запущен: автоматическая permission review дважды завершилась тайм-аутом. Для возобновления публикации не нужны изменения кода/новый Site, нужен рабочий ответ Sites credential.

18.09.2026: публикация восстановлена. Версия 9 succeeded, SHA 12ac8c18f5f6e15a8d0739d600b20228d23617ef. Version appgprj_6aa69379a8488191bbdcbcb5d86760f9~appgver_f8e057dff0688191954fbaa453cd3d36. Deployment appgdep_6aad6e650f7481919c96c95991b2bf8f. URL https://arpel-preview.kintoppdemo805.chatgpt.site . Загрузка архива вновь завершилась ошибкой blob upload; использован проверенный Git/dist source-build fallback. Предыдущие записи блокировки публикации исторические, проблема текущей публикации решена.

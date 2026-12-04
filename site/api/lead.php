<?php
/* АРПЕЛ — приём заявок с сайта.
   Заявка сохраняется в журнал на сервере (Россия, вне папки сайта), целиком уходит на почту,
   а в Телеграм - только уведомление без имени и телефона (152-ФЗ: персональные данные не уходят за границу).
   Настройки: ~/arpel.ru/private/config.php (на сервере, не в git):
     <?php return array('bot_token' => '...', 'chat_id' => '...', 'mail_to' => '...', 'mail_from' => 'zayavki@arpel.ru');
   Код совместим с PHP 5.6 — такая версия сейчас стоит на хостинге. */

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
date_default_timezone_set('Europe/Moscow');

$PRIVATE = dirname(dirname(__DIR__)) . '/private';

function reply($code, $data) {
    http_response_code($code);
    echo json_encode($data, JSON_UNESCAPED_UNICODE);
    exit;
}
function cut($s, $max) {
    return function_exists('mb_substr') ? mb_substr($s, 0, $max, 'UTF-8') : substr($s, 0, $max);
}
function field($d, $key, $max) {
    if (!isset($d[$key]) || !is_scalar($d[$key])) return '';
    return cut(trim(preg_replace('/[\x00-\x09\x0B-\x1F\x7F]/u', '', (string)$d[$key])), $max);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') reply(405, array('ok' => false, 'error' => 'method'));
$raw = file_get_contents('php://input');
if (strlen($raw) > 20000) reply(413, array('ok' => false, 'error' => 'size'));
$d = json_decode($raw, true);
if (!is_array($d)) reply(400, array('ok' => false, 'error' => 'format'));

// ловушка для ботов: это поле человек не видит и не заполняет
if (field($d, 'website', 100) !== '') reply(200, array('ok' => true));

$digits = preg_replace('/\D/', '', field($d, 'phone', 40));
if (strlen($digits) === 11 && $digits[0] === '8') $digits = '7' . substr($digits, 1);
if (strlen($digits) !== 11 || $digits[0] !== '7') reply(422, array('ok' => false, 'error' => 'phone'));
if (empty($d['consent'])) reply(422, array('ok' => false, 'error' => 'consent'));
$phone = '+7 ' . substr($digits, 1, 3) . ' ' . substr($digits, 4, 3) . '-' . substr($digits, 7, 2) . '-' . substr($digits, 9, 2);

$utm = '';
if (isset($d['utm']) && is_array($d['utm'])) {
    $parts = array();
    foreach ($d['utm'] as $k => $v) if (is_scalar($v)) $parts[] = cut(preg_replace('/[^a-z_]/', '', $k), 20) . '=' . cut((string)$v, 100);
    $utm = implode(' ', $parts);
}
$lead = array(
    'time'     => date('d.m.Y H:i'),
    'name'     => field($d, 'name', 100),
    'phone'    => $phone,
    'interest' => field($d, 'interest', 60),
    'page'     => field($d, 'page', 200),
    'landing'  => field($d, 'landing', 200),
    'referrer' => field($d, 'referrer', 300),
    'utm'      => $utm,
    'details'  => field($d, 'details', 2000),
    'ip'       => isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '',
);

if (!is_dir($PRIVATE)) @mkdir($PRIVATE, 0700, true);

// не больше 5 заявок с одного адреса за 10 минут
$rateFile = $PRIVATE . '/rate.json';
$now = time();
$rate = is_file($rateFile) ? json_decode((string)@file_get_contents($rateFile), true) : array();
if (!is_array($rate)) $rate = array();
foreach ($rate as $ip => $times) {
    $rate[$ip] = array_values(array_filter((array)$times, function ($t) use ($now) { return $now - $t < 600; }));
    if (!$rate[$ip]) unset($rate[$ip]);
}
$key = md5($lead['ip']);
if (isset($rate[$key]) && count($rate[$key]) >= 5) reply(429, array('ok' => false, 'error' => 'rate'));
$rate[$key][] = $now;
@file_put_contents($rateFile, json_encode($rate), LOCK_EX);

// журнал заявок: таблица, открывается в Excel
$csv = $PRIVATE . '/leads.csv';
$isNew = !is_file($csv);
$fh = @fopen($csv, 'a');
if (!$fh) reply(500, array('ok' => false, 'error' => 'storage'));
flock($fh, LOCK_EX);
if ($isNew) {
    fwrite($fh, "\xEF\xBB\xBF");
    fputcsv($fh, array('Время (МСК)', 'Имя', 'Телефон', 'Интерес', 'Страница', 'Первая страница', 'Откуда пришёл', 'Метки', 'Детали', 'IP'), ';');
}
// значения, которые Excel принял бы за формулу, сдвигаем пробелом
fputcsv($fh, array_map(function ($v) { return preg_match('/^[=+\-@]/', $v) ? ' ' . $v : $v; }, array_values($lead)), ';');
flock($fh, LOCK_UN);
fclose($fh);

// Настройки на сервере (не в git): ~/arpel.ru/private/config.php
//   bot_token, chat_id - бот и группа «АРПЕЛ заявки» (туда только уведомление, без имени и телефона)
//   mail_to            - почта, куда уходит заявка целиком
//   mail_from          - адрес отправителя на домене сайта (для SPF)
$cfgFile = $PRIVATE . '/config.php';
$cfg = is_file($cfgFile) ? include $cfgFile : array();
if (!is_array($cfg)) $cfg = array();

$PAGES = array('/' => 'Главная', '/rent/' => 'Аренда', '/sales/' => 'Продажа', '/production/' => 'Производство', '/heating/' => 'Монтаж отопления');
$path = parse_url($lead['page'], PHP_URL_PATH);
$pageName = ($path && isset($PAGES[$path])) ? $PAGES[$path] : ($path ? $path : 'не указана');

// 1. Заявка целиком - на почту (сервер почты в России)
$mailed = false;
if (!empty($cfg['mail_to'])) {
    $from = !empty($cfg['mail_from']) ? $cfg['mail_from'] : 'zayavki@arpel.ru';
    $body = array('Новая заявка с сайта arpel.ru', '');
    $body[] = 'Имя: ' . ($lead['name'] !== '' ? $lead['name'] : '-');
    $body[] = 'Телефон: ' . $lead['phone'];
    if ($lead['interest'] !== '') $body[] = 'Интерес: ' . $lead['interest'];
    $body[] = 'Страница: ' . $pageName . ' (' . $lead['page'] . ')';
    if ($lead['landing'] !== '' && $lead['landing'] !== $lead['page']) $body[] = 'Первая страница: ' . $lead['landing'];
    $body[] = 'Откуда пришёл: ' . ($lead['referrer'] !== '' ? $lead['referrer'] : 'прямой заход');
    if ($lead['utm'] !== '') $body[] = 'Рекламные метки: ' . $lead['utm'];
    if ($lead['details'] !== '') { $body[] = ''; $body[] = $lead['details']; }
    $body[] = '';
    $body[] = 'Время: ' . $lead['time'] . ' МСК';
    $subject = '=?UTF-8?B?' . base64_encode('Заявка с arpel.ru: ' . $pageName . ', ' . $lead['phone']) . '?=';
    $headers = 'From: =?UTF-8?B?' . base64_encode('Сайт АРПЕЛ') . "?= <$from>\r\n"
             . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
    $mailed = @mail($cfg['mail_to'], $subject, implode("\r\n", $body), $headers, '-f' . $from);
    if (!$mailed) @file_put_contents($PRIVATE . '/mail-errors.log', date('c') . " mail() вернул ошибку\n", FILE_APPEND);
}

// 2. Уведомление в Telegram - без персональных данных
if (!empty($cfg['bot_token']) && !empty($cfg['chat_id']) && function_exists('curl_init')) {
    $lines = array('Новая заявка с arpel.ru');
    $lines[] = 'Страница: ' . $pageName;
    $lines[] = 'Время: ' . $lead['time'] . ' МСК';
    if (!empty($cfg['mail_to'])) {
        $lines[] = $mailed ? 'Подробности на почте ' . $cfg['mail_to']
                           : 'Письмо на ' . $cfg['mail_to'] . ' НЕ ушло - заявка сохранена в журнале на сервере';
    }
    $ch = curl_init('https://api.telegram.org/bot' . $cfg['bot_token'] . '/sendMessage');
    curl_setopt_array($ch, array(
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query(array('chat_id' => $cfg['chat_id'], 'text' => implode("\n", $lines), 'disable_web_page_preview' => 'true')),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 10,
    ));
    $res = curl_exec($ch);
    if ($res === false || curl_getinfo($ch, CURLINFO_HTTP_CODE) !== 200)
        @file_put_contents($PRIVATE . '/telegram-errors.log', date('c') . ' ' . curl_error($ch) . ' ' . cut((string)$res, 300) . "\n", FILE_APPEND);
    curl_close($ch);
}

reply(200, array('ok' => true));

$digits = preg_replace('/\D/', '', field($d, 'phone', 40));
if (strlen($digits) === 11 && $digits[0] === '8') $digits = '7' . substr($digits, 1);
if (strlen($digits) !== 11 || $digits[0] !== '7') reply(422, array('ok' => false, 'error' => 'phone'));
if (empty($d['consent'])) reply(422, array('ok' => false, 'error' => 'consent'));
$phone = '+7 ' . substr($digits, 1, 3) . ' ' . substr($digits, 4, 3) . '-' . substr($digits, 7, 2) . '-' . substr($digits, 9, 2);

$utm = '';
if (isset($d['utm']) && is_array($d['utm'])) {
    $parts = array();
    foreach ($d['utm'] as $k => $v) if (is_scalar($v)) $parts[] = cut(preg_replace('/[^a-z_]/', '', $k), 20) . '=' . cut((string)$v, 100);
    $utm = implode(' ', $parts);
}
$lead = array(
    'time'     => date('d.m.Y H:i'),
    'name'     => field($d, 'name', 100),
    'phone'    => $phone,
    'interest' => field($d, 'interest', 60),
    'page'     => field($d, 'page', 200),
    'landing'  => field($d, 'landing', 200),
    'referrer' => field($d, 'referrer', 300),
    'utm'      => $utm,
    'details'  => field($d, 'details', 2000),
    'ip'       => isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '',
);

if (!is_dir($PRIVATE)) @mkdir($PRIVATE, 0700, true);

// не больше 5 заявок с одного адреса за 10 минут
$rateFile = $PRIVATE . '/rate.json';
$now = time();
$rate = is_file($rateFile) ? json_decode((string)@file_get_contents($rateFile), true) : array();
if (!is_array($rate)) $rate = array();
foreach ($rate as $ip => $times) {
    $rate[$ip] = array_values(array_filter((array)$times, function ($t) use ($now) { return $now - $t < 600; }));
    if (!$rate[$ip]) unset($rate[$ip]);
}
$key = md5($lead['ip']);
if (isset($rate[$key]) && count($rate[$key]) >= 5) reply(429, array('ok' => false, 'error' => 'rate'));
$rate[$key][] = $now;
@file_put_contents($rateFile, json_encode($rate), LOCK_EX);

// журнал заявок: таблица, открывается в Excel
$csv = $PRIVATE . '/leads.csv';
$isNew = !is_file($csv);
$fh = @fopen($csv, 'a');
if (!$fh) reply(500, array('ok' => false, 'error' => 'storage'));
flock($fh, LOCK_EX);
if ($isNew) {
    fwrite($fh, "\xEF\xBB\xBF");
    fputcsv($fh, array('Время (МСК)', 'Имя', 'Телефон', 'Интерес', 'Страница', 'Первая страница', 'Откуда пришёл', 'Метки', 'Детали', 'IP'), ';');
}
// значения, которые Excel принял бы за формулу, сдвигаем пробелом
fputcsv($fh, array_map(function ($v) { return preg_match('/^[=+\-@]/', $v) ? ' ' . $v : $v; }, array_values($lead)), ';');
flock($fh, LOCK_UN);
fclose($fh);

// Телеграм
$sent = false;
$cfgFile = $PRIVATE . '/config.php';
$cfg = is_file($cfgFile) ? include $cfgFile : null;
if (is_array($cfg) && !empty($cfg['bot_token']) && !empty($cfg['chat_id']) && function_exists('curl_init')) {
    $lines = array('Новая заявка с arpel.ru', '');
    $lines[] = 'Имя: ' . ($lead['name'] !== '' ? $lead['name'] : '-');
    $lines[] = 'Телефон: ' . $lead['phone'];
    if ($lead['interest'] !== '') $lines[] = 'Интерес: ' . $lead['interest'];
    $lines[] = 'Страница: ' . $lead['page'];
    if ($lead['landing'] !== '' && $lead['landing'] !== $lead['page']) $lines[] = 'Первая страница: ' . $lead['landing'];
    $lines[] = 'Откуда: ' . ($lead['referrer'] !== '' ? $lead['referrer'] : 'прямой заход');
    if ($lead['utm'] !== '') $lines[] = 'Метки: ' . $lead['utm'];
    if ($lead['details'] !== '') { $lines[] = ''; $lines[] = $lead['details']; }
    $lines[] = '';
    $lines[] = $lead['time'] . ' МСК';
    $ch = curl_init('https://api.telegram.org/bot' . $cfg['bot_token'] . '/sendMessage');
    curl_setopt_array($ch, array(
        CURLOPT_POST => true,
        CURLOPT_POSTFIELDS => http_build_query(array('chat_id' => $cfg['chat_id'], 'text' => implode("\n", $lines), 'disable_web_page_preview' => 'true')),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT => 10,
    ));
    $res = curl_exec($ch);
    $sent = $res !== false && curl_getinfo($ch, CURLINFO_HTTP_CODE) === 200;
    if (!$sent) @file_put_contents($PRIVATE . '/telegram-errors.log', date('c') . ' ' . curl_error($ch) . ' ' . cut((string)$res, 300) . "\n", FILE_APPEND);
    curl_close($ch);
}

reply(200, array('ok' => true));

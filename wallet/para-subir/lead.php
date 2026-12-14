<?php
// Receptor del formulario: valida, crea o actualiza el contacto en el CRM y responde 200 solo si quedó guardado.
// El token vive fuera de public_html. La marca la define la carpeta en la que está este archivo.
declare(strict_types=1);
ini_set('display_errors', '0');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function fin(int $code, array $out): void { http_response_code($code); echo json_encode($out); exit; }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Allow: POST'); fin(405, ['ok' => false]); }
if (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== 0) fin(415, ['ok' => false]);
$origen = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origen !== '' && parse_url($origen, PHP_URL_HOST) !== ($_SERVER['HTTP_HOST'] ?? '')) fin(403, ['ok' => false]);

$todo = @include dirname(__DIR__, 2) . '/binvank-conf.php';
$marca = basename(__DIR__) === 'binvank-wallet' ? 'wallet' : 'broker';
$c = is_array($todo) ? ($todo[$marca] ?? null) : null;
if (!$c) { error_log('binvank: falta configuracion'); fin(500, ['ok' => false]); }

$d = json_decode((string) file_get_contents('php://input', false, null, 0, 10000), true);
if (!is_array($d)) fin(400, ['ok' => false]);
$t = function (string $k, int $max) use ($d): string {
    $v = isset($d[$k]) && is_string($d[$k]) ? $d[$k] : '';
    return mb_substr(trim((string) preg_replace('/[\x00-\x1F\x7F<>]+/u', ' ', $v)), 0, $max);
};
$nombre = $t('first_name', 80); $correo = strtolower($t('email', 254));
$pais = $t('country', 2); $segmento = $t('segmento', 40); $pagina = $t('pagina_origen', 60);
if ($nombre === '' || !filter_var($correo, FILTER_VALIDATE_EMAIL) || !in_array($pais, $c['paises'], true)
    || !isset($c['segmentos'][$segmento]) || !in_array($pagina, $c['paginas'], true) || ($d['consent'] ?? null) !== true) {
    fin(422, ['ok' => false]);
}

$valores = ['segmento' => $c['segmentos'][$segmento], 'pagina_origen' => $pagina, 'consent' => 'true'];
foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'] as $k) {
    $v = $t($k, 200); if ($v !== '') $valores[$k] = $v;
}
function crm(string $ruta, ?array $cuerpo, string $token): array {
    $h = curl_init('https://services.leadconnectorhq.com' . $ruta);
    if ($cuerpo !== null) curl_setopt_array($h, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($cuerpo, JSON_UNESCAPED_UNICODE)]);
    curl_setopt_array($h, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20, CURLOPT_CONNECTTIMEOUT => 8,
        CURLOPT_HTTPHEADER => ['Authorization: Bearer ' . $token, 'Version: 2021-07-28', 'Content-Type: application/json', 'Accept: application/json']]);
    $r = curl_exec($h); $s = (int) curl_getinfo($h, CURLINFO_HTTP_CODE);
    return [$s, json_decode((string) $r, true)];
}

// El origen inicial no se sobrescribe: quien ya entró por el formulario, o ya trae utm_source, conserva sus UTM.
[$s, $r] = crm('/contacts/search/duplicate?locationId=' . rawurlencode($c['location']) . '&email=' . rawurlencode($correo), null, $c['token']);
if ($s < 200 || $s > 299) { error_log("binvank $marca: busqueda $s"); fin(502, ['ok' => false]); }
$previo = $r['contact'] ?? null;
$conOrigen = is_array($previo) && (in_array('entrada - ' . $marca, $previo['tags'] ?? [], true)
    || array_filter($previo['customFields'] ?? [], fn($f) => ($f['id'] ?? '') === $c['campos']['utm_source'] && ($f['value'] ?? '') !== ''));
if ($conOrigen) foreach (['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'] as $k) unset($valores[$k]);
$sinUtm = !$conOrigen && !isset($valores['utm_source']);
$campos = [];
foreach ($valores as $k => $v) $campos[] = ['id' => $c['campos'][$k], 'field_value' => $v];

[$s, $r] = crm('/contacts/upsert', ['locationId' => $c['location'], 'firstName' => $nombre, 'email' => $correo, 'country' => $pais, 'customFields' => $campos], $c['token']);
$id = $r['contact']['id'] ?? '';
if ($s < 200 || $s > 299 || $id === '') { error_log("binvank $marca: contacto $s"); fin(502, ['ok' => false]); }

// Las etiquetas se suman aparte: enviarlas en el upsert borraría las que el contacto ya tiene.
// En vista previa, prueba-mat entra primero para que el flujo la encuentre.
$grupos = $c['vista_previa'] ? [['prueba-mat'], ['entrada - ' . $marca]] : [['entrada - ' . $marca]];
if ($sinUtm) array_unshift($grupos, ['sin utm']); // la cuenta el tablero
foreach ($grupos as $g) {
    [$s] = crm("/contacts/$id/tags", ['tags' => $g], $c['token']);
    if ($s < 200 || $s > 299) { error_log("binvank $marca: etiqueta $s"); fin(502, ['ok' => false]); }
}
fin(200, ['ok' => true]);

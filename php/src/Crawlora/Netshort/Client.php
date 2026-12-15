<?php

declare(strict_types=1);

namespace Crawlora\Netshort;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'netshort';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 10;
    public const OPERATION_IDS = ["netshort-browse", "netshort-genres", "netshort-home", "netshort-hot", "netshort-label", "netshort-plots", "netshort-popular-labels", "netshort-search", "netshort-title", "netshort-toplist"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"netshort-browse": {"bodyParam": null, "bodyRequired": false, "id": "netshort-browse", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 10 titles, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-genres": {"bodyParam": null, "bodyRequired": false, "id": "netshort-genres", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/netshort/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-home": {"bodyParam": null, "bodyRequired": false, "id": "netshort-home", "method": "GET", "params": [{"description": "Locale, defaults to en (the un-prefixed default)", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/netshort/home", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-hot": {"bodyParam": null, "bodyRequired": false, "id": "netshort-hot", "method": "GET", "params": [{"description": "Locale, defaults to en (the un-prefixed default)", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 20 titles, defaults to 1; a page past the end is a 404", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/hot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-label": {"bodyParam": null, "bodyRequired": false, "id": "netshort-label", "method": "GET", "params": [{"description": "Type-2 labelId from netshort-genres", "in": "query", "name": "label_id", "required": true, "type": "string", "x-example": "2117544125728063490"}, {"description": "labelName of the same label from netshort-genres; it is part of the site's own path", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "Revenge"}, {"description": "1-based page of 24 titles, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/label", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "label_id", "required": true, "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-plots": {"bodyParam": null, "bodyRequired": false, "id": "netshort-plots", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 24 titles, defaults to 1; a page past the end is a 404", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/plots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-popular-labels": {"bodyParam": null, "bodyRequired": false, "id": "netshort-popular-labels", "method": "GET", "params": [{"description": "Locale sent as content-language", "enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string", "x-example": "en_US"}], "path": "/netshort/popular-labels", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-search": {"bodyParam": null, "bodyRequired": false, "id": "netshort-search", "method": "GET", "params": [{"description": "Keyword to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "love"}, {"description": "1-based result page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-50, default 10; the upstream floors page 1 at 15 items", "in": "query", "name": "page_size", "type": "integer", "x-example": 10}, {"description": "Locale sent as content-language; results are locale-specific", "enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string", "x-example": "en_US"}], "path": "/netshort/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-title": {"bodyParam": null, "bodyRequired": false, "id": "netshort-title", "method": "GET", "params": [{"description": "shortPlayId from any catalogue card or search result", "in": "query", "name": "title_id", "required": true, "type": "string", "x-example": "2112388670085812226"}, {"description": "Optional slug from the card URL (the text between /episode/ and the trailing -id); the id resolves the route", "in": "query", "name": "slug", "type": "string", "x-example": "the-dragons-silly-captive"}], "path": "/netshort/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "title_id", "required": true, "type": "string"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-toplist": {"bodyParam": null, "bodyRequired": false, "id": "netshort-toplist", "method": "GET", "params": [{"description": "Board slug", "enum": ["trending-short-dramas", "new-short-drama-releases", "recommended-short-dramas", "exclusive-original-short-dramas"], "in": "query", "name": "board", "required": true, "type": "string", "x-example": "trending-short-dramas"}], "path": "/netshort/toplist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending-short-dramas", "new-short-drama-releases", "recommended-short-dramas", "exclusive-original-short-dramas"], "in": "query", "name": "board", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-netshort-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-browse", $params, $responseType);
    }
    public function genres(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-genres", $params, $responseType);
    }
    public function home(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-home", $params, $responseType);
    }
    public function hot(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-hot", $params, $responseType);
    }
    public function label(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-label", $params, $responseType);
    }
    public function plots(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-plots", $params, $responseType);
    }
    public function popular_labels(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-popular-labels", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-search", $params, $responseType);
    }
    public function title(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-title", $params, $responseType);
    }
    public function toplist(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("netshort-toplist", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}

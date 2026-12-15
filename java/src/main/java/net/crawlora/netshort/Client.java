package net.crawlora.netshort;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the NetShort endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 10;
    public static final List<String> OPERATION_IDS = List.of(
            "netshort-browse",
            "netshort-genres",
            "netshort-home",
            "netshort-hot",
            "netshort-label",
            "netshort-plots",
            "netshort-popular-labels",
            "netshort-search",
            "netshort-title",
            "netshort-toplist"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("netshort-browse", new Operation("netshort-browse", "GET", "/netshort/browse", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("netshort-genres", new Operation("netshort-genres", "GET", "/netshort/genres", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"), "csv"))), List.of("application/json")));
        operations.put("netshort-home", new Operation("netshort-home", "GET", "/netshort/home", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"), "csv"))), List.of("application/json")));
        operations.put("netshort-hot", new Operation("netshort-hot", "GET", "/netshort/hot", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("netshort-label", new Operation("netshort-label", "GET", "/netshort/label", Map.ofEntries(Map.entry("label_id", new Param("label_id", "query", true, "string", List.of(), "csv")), Map.entry("name", new Param("name", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("netshort-plots", new Operation("netshort-plots", "GET", "/netshort/plots", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("netshort-popular-labels", new Operation("netshort-popular-labels", "GET", "/netshort/popular-labels", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"), "csv"))), List.of("application/json")));
        operations.put("netshort-search", new Operation("netshort-search", "GET", "/netshort/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"), "csv"))), List.of("application/json")));
        operations.put("netshort-title", new Operation("netshort-title", "GET", "/netshort/title", Map.ofEntries(Map.entry("title_id", new Param("title_id", "query", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("netshort-toplist", new Operation("netshort-toplist", "GET", "/netshort/toplist", Map.ofEntries(Map.entry("board", new Param("board", "query", true, "string", List.of("trending-short-dramas", "new-short-drama-releases", "recommended-short-dramas", "exclusive-original-short-dramas"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown NetShort operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object browse(Map<String, ?> params) { return request("netshort-browse", params); }
    public Object genres(Map<String, ?> params) { return request("netshort-genres", params); }
    public Object home(Map<String, ?> params) { return request("netshort-home", params); }
    public Object hot(Map<String, ?> params) { return request("netshort-hot", params); }
    public Object label(Map<String, ?> params) { return request("netshort-label", params); }
    public Object plots(Map<String, ?> params) { return request("netshort-plots", params); }
    public Object popularLabels(Map<String, ?> params) { return request("netshort-popular-labels", params); }
    public Object search(Map<String, ?> params) { return request("netshort-search", params); }
    public Object title(Map<String, ?> params) { return request("netshort-title", params); }
    public Object toplist(Map<String, ?> params) { return request("netshort-toplist", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}

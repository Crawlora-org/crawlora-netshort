require "json"
require "net/http"
require "uri"

module Crawlora
  module Netshort
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"netshort-browse": {"bodyParam": null, "bodyRequired": false, "id": "netshort-browse", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 10 titles, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-genres": {"bodyParam": null, "bodyRequired": false, "id": "netshort-genres", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/netshort/genres", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-home": {"bodyParam": null, "bodyRequired": false, "id": "netshort-home", "method": "GET", "params": [{"description": "Locale, defaults to en (the un-prefixed default)", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/netshort/home", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-hot": {"bodyParam": null, "bodyRequired": false, "id": "netshort-hot", "method": "GET", "params": [{"description": "Locale, defaults to en (the un-prefixed default)", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 20 titles, defaults to 1; a page past the end is a 404", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/hot", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-label": {"bodyParam": null, "bodyRequired": false, "id": "netshort-label", "method": "GET", "params": [{"description": "Type-2 labelId from netshort-genres", "in": "query", "name": "label_id", "required": true, "type": "string", "x-example": "2117544125728063490"}, {"description": "labelName of the same label from netshort-genres; it is part of the site's own path", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "Revenge"}, {"description": "1-based page of 24 titles, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/label", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "label_id", "required": true, "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-plots": {"bodyParam": null, "bodyRequired": false, "id": "netshort-plots", "method": "GET", "params": [{"description": "Locale, defaults to en", "enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string", "x-example": "en"}, {"description": "1-based page of 24 titles, defaults to 1; a page past the end is a 404", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/netshort/plots", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "ar", "cn", "de", "es", "fr", "hi", "id", "it", "ja", "ko", "ms", "pt", "th", "tr", "vi", "zh"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "netshort-popular-labels": {"bodyParam": null, "bodyRequired": false, "id": "netshort-popular-labels", "method": "GET", "params": [{"description": "Locale sent as content-language", "enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string", "x-example": "en_US"}], "path": "/netshort/popular-labels", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-search": {"bodyParam": null, "bodyRequired": false, "id": "netshort-search", "method": "GET", "params": [{"description": "Keyword to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "love"}, {"description": "1-based result page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-50, default 10; the upstream floors page 1 at 15 items", "in": "query", "name": "page_size", "type": "integer", "x-example": 10}, {"description": "Locale sent as content-language; results are locale-specific", "enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string", "x-example": "en_US"}], "path": "/netshort/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["en_US", "zh_TW", "ja_JP", "ko_KR", "es_ES", "th_TH", "id_ID", "pt_PT", "zh_CN", "it_IT", "de_DE", "fr_FR", "tr_TR", "ms_MY", "ar_AE", "vi_VN", "hi_IN"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-title": {"bodyParam": null, "bodyRequired": false, "id": "netshort-title", "method": "GET", "params": [{"description": "shortPlayId from any catalogue card or search result", "in": "query", "name": "title_id", "required": true, "type": "string", "x-example": "2112388670085812226"}, {"description": "Optional slug from the card URL (the text between /episode/ and the trailing -id); the id resolves the route", "in": "query", "name": "slug", "type": "string", "x-example": "the-dragons-silly-captive"}], "path": "/netshort/title", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "title_id", "required": true, "type": "string"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "netshort-toplist": {"bodyParam": null, "bodyRequired": false, "id": "netshort-toplist", "method": "GET", "params": [{"description": "Board slug", "enum": ["trending-short-dramas", "new-short-drama-releases", "recommended-short-dramas", "exclusive-original-short-dramas"], "in": "query", "name": "board", "required": true, "type": "string", "x-example": "trending-short-dramas"}], "path": "/netshort/toplist", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["trending-short-dramas", "new-short-drama-releases", "recommended-short-dramas", "exclusive-original-short-dramas"], "in": "query", "name": "board", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["netshort-browse", "netshort-genres", "netshort-home", "netshort-hot", "netshort-label", "netshort-plots", "netshort-popular-labels", "netshort-search", "netshort-title", "netshort-toplist"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-netshort-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-browse', params, response_type: response_type)
      end
      define_method('genres') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-genres', params, response_type: response_type)
      end
      define_method('home') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-home', params, response_type: response_type)
      end
      define_method('hot') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-hot', params, response_type: response_type)
      end
      define_method('label') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-label', params, response_type: response_type)
      end
      define_method('plots') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-plots', params, response_type: response_type)
      end
      define_method('popular_labels') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-popular-labels', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-search', params, response_type: response_type)
      end
      define_method('title') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-title', params, response_type: response_type)
      end
      define_method('toplist') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('netshort-toplist', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end

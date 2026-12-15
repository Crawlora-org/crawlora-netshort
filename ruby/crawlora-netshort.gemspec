require_relative "lib/crawlora/netshort/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-netshort"
  spec.version = Crawlora::Netshort::VERSION
  spec.summary = "NetShort API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted NetShort API. Access short-drama discovery, search, genres, labels, rankings, and public title details. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=netshort-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-netshort", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-netshort/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

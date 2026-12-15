import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class NetShortClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-netshort-js/0.1.0" });
    this["browse"] = (...args) => this.request("netshort-browse", ...args);
    this["genres"] = (...args) => this.request("netshort-genres", ...args);
    this["home"] = (...args) => this.request("netshort-home", ...args);
    this["hot"] = (...args) => this.request("netshort-hot", ...args);
    this["label"] = (...args) => this.request("netshort-label", ...args);
    this["plots"] = (...args) => this.request("netshort-plots", ...args);
    this["popularLabels"] = (...args) => this.request("netshort-popular-labels", ...args);
    this["search"] = (...args) => this.request("netshort-search", ...args);
    this["title"] = (...args) => this.request("netshort-title", ...args);
    this["toplist"] = (...args) => this.request("netshort-toplist", ...args);
  }
}

export { NetShortClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default NetShortClient;

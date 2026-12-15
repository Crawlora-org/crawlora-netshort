import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class NetShortClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browse(params?: OperationParamsMap["netshort-browse"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genres(params?: OperationParamsMap["netshort-genres"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  home(params?: OperationParamsMap["netshort-home"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hot(params?: OperationParamsMap["netshort-hot"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  label(params: OperationParamsMap["netshort-label"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  plots(params?: OperationParamsMap["netshort-plots"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  popularLabels(params?: OperationParamsMap["netshort-popular-labels"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["netshort-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  title(params: OperationParamsMap["netshort-title"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  toplist(params: OperationParamsMap["netshort-toplist"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browse(params?: OperationParamsMap["netshort-browse"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genres(params?: OperationParamsMap["netshort-genres"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  home(params?: OperationParamsMap["netshort-home"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hot(params?: OperationParamsMap["netshort-hot"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  label(params: OperationParamsMap["netshort-label"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  plots(params?: OperationParamsMap["netshort-plots"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  popularLabels(params?: OperationParamsMap["netshort-popular-labels"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["netshort-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  title(params: OperationParamsMap["netshort-title"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  toplist(params: OperationParamsMap["netshort-toplist"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  browse(...args: OperationRequestArgs<"netshort-browse">): Promise<OperationResponseMap["netshort-browse"]>;
  genres(...args: OperationRequestArgs<"netshort-genres">): Promise<OperationResponseMap["netshort-genres"]>;
  home(...args: OperationRequestArgs<"netshort-home">): Promise<OperationResponseMap["netshort-home"]>;
  hot(...args: OperationRequestArgs<"netshort-hot">): Promise<OperationResponseMap["netshort-hot"]>;
  label(...args: OperationRequestArgs<"netshort-label">): Promise<OperationResponseMap["netshort-label"]>;
  plots(...args: OperationRequestArgs<"netshort-plots">): Promise<OperationResponseMap["netshort-plots"]>;
  popularLabels(...args: OperationRequestArgs<"netshort-popular-labels">): Promise<OperationResponseMap["netshort-popular-labels"]>;
  search(...args: OperationRequestArgs<"netshort-search">): Promise<OperationResponseMap["netshort-search"]>;
  title(...args: OperationRequestArgs<"netshort-title">): Promise<OperationResponseMap["netshort-title"]>;
  toplist(...args: OperationRequestArgs<"netshort-toplist">): Promise<OperationResponseMap["netshort-toplist"]>;
}
export { NetShortClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default NetShortClient;

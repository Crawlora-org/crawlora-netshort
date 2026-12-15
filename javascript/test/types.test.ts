import { NetShortClient } from "../src/index.js";

const client = new NetShortClient({ apiKey: "test-key" });
void client.label({"label_id": "sample", "name": "sample"});
void client.request("netshort-label", {"label_id": "sample", "name": "sample"});
const streamResponse: Promise<Response> = client.request("netshort-label", {"label_id": "sample", "name": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("netshort-label", {"label_id": "sample", "name": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.label({"label_id": "sample", "name": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("netshort-label", {"label_id": "sample", "name": "sample", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("netshort-label", {"label_id": "sample", "name": "sample"}, { responseType: "text" });
void rawText;


void client.browse();
void client.request("netshort-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.label();

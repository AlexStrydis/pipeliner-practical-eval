const request = require("supertest");
const app = require("../src/app");

describe("GET /", () => {
  it("lists the parcels", () => request(app).get("/").expect(200));
});

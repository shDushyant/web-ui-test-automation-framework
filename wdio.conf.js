const path = require("path");
const { pathToFileURL } = require("url");

const browserName = (process.env.BROWSER || "chrome").toLowerCase();
const appUrl = process.env.BASE_URL || pathToFileURL(path.join(__dirname, "app", "index.html")).href;

exports.config = {
  runner: "local",
  specs: ["./tests/wdio/**/*.js"],
  maxInstances: 1,
  capabilities: [
    {
      browserName,
      acceptInsecureCerts: true
    }
  ],
  logLevel: "error",
  framework: "mocha",
  reporters: ["spec"],
  mochaOpts: {
    ui: "bdd",
    timeout: 30000
  },
  baseUrl: appUrl
};


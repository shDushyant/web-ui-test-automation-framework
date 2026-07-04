describe("QA Command Center", () => {
  beforeEach(async () => {
    await browser.url(browser.options.baseUrl);
  });

  it("shows framework metrics", async () => {
    await expect($("[data-testid='browser-count']")).toHaveText("3");
    await expect($("[data-testid='component-count']")).toHaveText("40+");
    await expect($("[data-testid='duplication-reduction']")).toHaveText("-60%");
  });

  it("filters the suite by browser", async () => {
    await $("[data-testid='filter-edge']").click();
    const visibleRows = await $$(".test-row:not([hidden]) strong");
    await expect(visibleRows[0]).toHaveText("Report export retry");
  });

  it("saves run settings", async () => {
    await $("[data-testid='browser-select']").selectByAttribute("value", "firefox");
    await $("[data-testid='base-url-input']").setValue("http://localhost:8080");
    await $("[data-testid='save-settings-button']").click();
    await expect($("[data-testid='settings-toast']")).toHaveText("Saved firefox run configuration.");
  });
});


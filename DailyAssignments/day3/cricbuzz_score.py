
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


def get_cricbuzz_score():

    with sync_playwright() as p:

        # Launch Chrome browser
        browser = p.chromium.launch(
            headless=False,
            channel="chrome"
        )

        page = browser.new_page()

        try:
            # Open Cricbuzz website
            page.goto(
                "https://www.cricbuzz.com/",
                wait_until="domcontentloaded",
                timeout=60000
            )

            print("Cricbuzz opened successfully")
            print("Waiting for live score...")

            # Complete CSS selector required by assignment
            selector = (
                r"body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark."
                r"wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper"
                r" > main > div.wb\:h-\[304px\].my-2"
                r" > div.carousal-list.w-full.relative.overflow-scroll."
                r"cbNoScrollbar.wb\:overflow-hidden"
                r" > div > div:nth-child(1) > div > div > div > a"
                r" > div.bg-white.px-4.pb-2"
            )

            # Wait for the required element
            score_element = page.locator(selector)

            score_element.wait_for(
                state="visible",
                timeout=30000
            )

            # Extract match score
            score = score_element.inner_text()

            print("\n===== CRICBUZZ LIVE SCORE =====")
            print(score)

            # Take screenshot
            page.screenshot(
                path="score.png",
                full_page=True
            )

            print("\nScreenshot saved as score.png")

        except PlaywrightTimeoutError:
            print("Error: Required score element did not load.")

        except Exception as e:
            print(f"Error: {e}")

        finally:
            browser.close()


if __name__ == "__main__":
    get_cricbuzz_score()

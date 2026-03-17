import asyncio
from playwright.async_api import async_playwright

async def get_user_api_data():
    async with async_playwright() as p:
        # Використовуємо persistent context, щоб зберігати сесію
        context = await p.chromium.launch_persistent_context(
            user_data_dir="user_data",  # <- тут зберігаються cookies, localStorage тощо
            headless=False
        )

        page = await context.new_page()

        await page.goto("https://my.telegram.org/auth")

        # Якщо ми вже авторизовані, Telegram одразу перекине на /apps
        # Тому можна перевірити URL
        if "auth" in page.url:
            await page.locator("#my_login_phone").type("+380974236729")
            await page.get_by_role("button", name="Next").click()

            code = input("Enter code: ")
            await page.type("#my_password", code)
            await page.get_by_role("button", name="Sign In").click()

            # Чекаємо редірект
            await page.wait_for_url("https://my.telegram.org/*")


        # if page.url == "https://my.telegram.org":

        await asyncio.sleep(2)
        print(page.url)

        # # Тепер ми точно на /apps
        if "apps" not in page.url:
            await page.goto("https://my.telegram.org/apps", wait_until="domcontentloaded")

        header2 = ""
        try:
            header2 = (await page.locator("#app_create_form h2").text_content()).strip()
        except Exception:
            print("Dont found header at: ", page.url)

        print("Header:", header2)
        if header2 == "Create new application":
            await page.locator("#app_title").type("wallnutt")
            await page.locator("#app_shortname").type("wallnutt")
            await page.locator("#app_url").type("https://my.telegram.org/apps")
            await page.locator('input[name="appplatform"][value="ubp"]').click()
            await page.locator("#app_save_btn").click()
        

        
        api_id = (await page.locator('label:has-text("App api_id")')
          .locator("xpath=..")
          .locator(".uneditable-input")
          .text_content()).strip()

        api_hash = (await page.locator('label:has-text("App api_hash")')
            .locator("xpath=..")
            .locator(".uneditable-input")
            .text_content()).strip()
        
        print(f"API_ID: {api_id} \nAPI_HASH: {api_hash}")
        return {
            "api_id": api_id,
            "api_hash": api_hash
        }
        # await asyncio.sleep(5)
        # await context.close()  # не закриваємо

# asyncio.run(get_user_api_data())
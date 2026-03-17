import asyncio

from playwright.async_api import async_playwright

class Playwright_manager():

	def __init__(self):
		self.playwright = None
		self.browser = None
		self.session = {}

	async def start(self):
		self.playwright = await async_playwright().start()
		self.browser = await self.playwright.chromium.launch(headless=False)

	async def stop(self):
		await self.browser.close()
		await self.playwright.stop()

	async def create_session(self, user_id: int, user_phone: str):
		context = await self.browser.new_context()
		page = await context.new_page()

		await page.goto("https://my.telegram.org/auth")

		await page.locator("#my_login_phone").type(user_phone)
		await page.get_by_role("button", name="Next").click()

		self.session[user_id] = page
	

	async def _create_user_app(self, user_id: int):
		page = self.session.get(user_id)

		if not page:
			return None
		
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
		

	async def submit_code(self, user_id: int, verify_code: str):
		page = self.session.get(user_id)

		if not page:
			return None
		
		await page.type("#my_password", verify_code)
		await page.get_by_role("button", name="Sign In").click()

		await asyncio.sleep(1)

		await page.wait_for_url("https://my.telegram.org/*")

		if "apps" not in page.url:
			await page.goto("https://my.telegram.org/apps")

		await self._create_user_app(user_id)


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
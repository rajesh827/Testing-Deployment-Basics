from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class NotesSeleniumTest(LiveServerTestCase):

    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        self.browser.quit()

    def test_notes_can_be_created(self):
        self.browser.get(self.live_server_url)

        title_input = self.browser.find_element(By.NAME, "title")
        description_input = self.browser.find_element(By.NAME, "description")

        title_input.send_keys("Math Notes")
        description_input.send_keys("This is a note for mathematics subject")


        self.browser.find_element(By.ID, "create-note-button").click()
        
        self.browser.save_screenshot('screenshot_1.png')

        time.sleep(2)

        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertIn("Math Notes", page_text)


    def test_error_occurs_if_description_is_less_than_10_chars_long(self):
        self.browser.get(self.live_server_url)

        title_input = self.browser.find_element(By.NAME, "title")
        description_input = self.browser.find_element(By.NAME, "description")

        title_input.send_keys("Science")
        description_input.send_keys("short")

        self.browser.find_element(By.ID, "create-note-button").click()
        self.browser.save_screenshot('screenshot_2.png')

        time.sleep(2)

        page_text = self.browser.find_element(By.TAG_NAME, "body").text 
        self.assertIn("Ensure this value has at least", page_text)
        
# pages/file_upload_page.py
class FileUploadPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Exit Intent')]"
    PAGE_TEXT = "//p[contains(text(), 'Choose a file on your system and then click upload. Or, drag and drop a file into the area below.')]"
    PAGE_UPLOAD = "//form[@method='POST']/input[@id='file-upload']"
    PAGE_BUTTON = "//form[@method='POST']/input[@id='button']"
    PAGE_AREA = "//div[@class='dz-success-mark dz-clickable'][@id='drag-drop-upload']"

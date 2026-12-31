from frappe.core.doctype.file.file import File

from frappe_gdrive_attachments.controller import gdrive_file_regex_match


class GDriveFile(File):
    """Treat files already moved to Google Drive as remote files.

    Private uploads get a relative `/api/method/...serve_file` URL, which Frappe
    neither recognises as remote nor finds on disk. Without this, copying such an
    attachment (e.g. on Amend) fails with "URL must start with http:// or https://".
    """

    @property
    def is_remote_file(self):
        if self.file_url and gdrive_file_regex_match(self.file_url):
            return True
        return super().is_remote_file

    def set_is_private(self):
        # Frappe derives is_private from a /private/ URL prefix, which Drive URLs
        # never have; keep the value passed in so copies of private files stay private
        if self.file_url and gdrive_file_regex_match(self.file_url):
            return
        super().set_is_private()

    def validate_file_on_disk(self):
        if self.file_url and gdrive_file_regex_match(self.file_url):
            return True
        return super().validate_file_on_disk()

    def exists_on_disk(self):
        # used by the duplicate check while copying attachments (Amend)
        if self.file_url and gdrive_file_regex_match(self.file_url):
            return True
        return super().exists_on_disk()

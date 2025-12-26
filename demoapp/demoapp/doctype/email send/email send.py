import frappe
from frappe import _
from frappe.model.documnet import documents

class EmailSend(Document):
    def validate(self):
        self.send_mail()
    def send_mail(self):
       
        template = "test" 
        #args = {
         #  "site_url":frappe.utils.get_url(),
          #  "full_name": self.customer_name
        #}
        frappe.sendmail(
            recipients=['rohithrangan02@gmail.com',self.email_id_section],
            template=template,
         #   args=args,
            subject=("this is a test mail"))
import email
import imaplib
from email.header import decode_header
import tkinter as tk
from tkinter import messagebox


def get_email_body(msg):
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get('Content-Disposition'))
            try:
                body = part.get_payload(decode=True).decode()
            except:
                continue
            if content_type == 'text/plain' and 'attachment' not in content_disposition:
                return body
    else:
        try:
            return msg.get_payload(decode=True).decode()
        except:
            return ""
    return ""


def fetch_emails():
    user_email = email_entry.get()
    app_password = password_entry.get()

    try:
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(user_email, app_password)
        mail.select("inbox")

        status, messages = mail.search(None, "ALL")
        email_ids = messages[0].split()[-5:]

        result_text.delete("1.0", tk.END)

        for e_id in email_ids:
            res, msg_data = mail.fetch(e_id, "(RFC822)")
            raw_email = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)

            subject = msg["Subject"]
            sender = msg["From"]
            body = get_email_body(msg)

            result_text.insert(
                tk.END, f"বিষয়: {subject}\nপ্রেরক: {sender}\nবডি: {body}\n{'-'*40}\n"
            )

        mail.close()
        mail.logout()

    except Exception as e:
        messagebox.showerror("ত্রুটি", f"লগইন করতে সমস্যা হচ্ছে: {e}")


root = tk.Tk()
root.title("জিমেইল মনিটর")

tk.Label(root, text="ইমেল এড্রেস:").pack(pady=5)
email_entry = tk.Entry(root, width=30)
email_entry.pack(pady=5)

tk.Label(root, text="অ্যাপ পাসওয়ার্ড:").pack(pady=5)
password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)

tk.Button(root, text="লগইন ও চেক করুন", command=fetch_emails).pack(pady=15)

result_text = tk.Text(root, height=20, width=50)
result_text.pack(pady=5)

root.mainloop()
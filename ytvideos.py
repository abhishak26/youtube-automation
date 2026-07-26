import webbrowser
import time

urls = [
    "https://youtu.be/LXgKBQfeVbY?si=IsoTcLkVvZ8FZQP9",
    "https://youtu.be/P-krBx9lX40?si=bHxiMrNEUrrWiPnW",
    "https://youtu.be/mvkpdWNJlI0?si=ikxLGFHwp7mAwjPp",
    "https://youtu.be/zM8hlglk0t4?si=0ggWHL0kZ7xwegIE",
    "https://youtu.be/6ir6hMifJXE?si=nKj_e2lmEe71qLSl",
    "https://youtu.be/KE4RvD9uYQc?si=XjwCzlevyx_N_4di",
    "https://youtu.be/oJaKRkddp3M?si=i7zp8d01kPS-X7_g",
    "https://youtu.be/9CXrisNSuw8?si=RuKu3EQ1euGay_kS",
    "https://youtu.be/9Ffh1Ag-3GE?si=NuWHQVKhwBTWqlnn",
    "https://youtu.be/lt-uSCzf_1Y?si=tVmLjyy054QCJU-O",
]

print(f"Opening {len(urls)} YouTube videos...")

for url in urls:
    webbrowser.open_new_tab(url)
    time.sleep(0)

print("Done!")
from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://asc.iitb.ac.in/acadmenu/index.jsp")

    print("\n--- ACTION REQUIRED ---")
    print("Log in manually. Once you see the menu, come back here.")

    while True:
        cmd = input("\nPress ENTER to print frame info (or type q to quit): ")
        if cmd == "q":
            break
        
        page = context.pages[-1]
        page.wait_for_load_state("domcontentloaded")

        print("-" * 50)
        print(f"DEBUG INFO | Title: {page.title()} | URL: {page.url}")
        print("-" * 50)

        frames = page.frames
        for i, frame in enumerate(frames):
            print(f"[{i}] NAME: {repr(frame.name)} | URL: {frame.url[:60]}")

        choice = int(input("\nGive index of frame to use (the frame with the list): "))

        if choice == 1000:
            continue
        else:
            try:
                # Initial count of links
                target_frame = page.frames[choice]
                count = target_frame.locator("a").count()
                print(f"\nLINK COUNT: {count}")

                # Create/Clear file
                with open("courselists.txt", "w", encoding="utf-8") as f:
                    f.write("COURSE LIST EXPORT\n\n")

                for j in range(1, count):
                    try:
                        # RE-LOCATE EVERYTHING every time we come back
                        target_frame = page.frames[choice]
                        links = target_frame.locator("a")
                        
                        current_link = links.nth(j)
                        link_text = current_link.inner_text().strip()
                        print(f"Clicking {j}: {link_text}")
                        
                        current_link.click()

                        # Wait for the specific course table to load
                        time.sleep(5) 

                        # Save HTML from the CURRENT state of the frame
                        html_data = target_frame.content()

                        with open("courselists.txt", "a", encoding="utf-8") as f:
                            f.write(f"\n--- DEPT: {link_text} ---\n")
                            f.write(html_data)
                            f.write("\n" + "="*50 + "\n")

                        # GO BACK to the list of departments
                        print("Going back to list...")

                        try:
                            # Use domcontentloaded and a shorter timeout (e.g., 5 seconds)
                            # This prevents the script from hanging for 30s on a slow footer
                            page.go_back(wait_until="domcontentloaded", timeout=5000)
                        except Exception as e:
                            print(f"Go_back timed out but continuing anyway...")

                        # Small manual wait to let Frame 3 specifically finish rendering
                        time.sleep(1)
                        

                    except Exception as e:
                        print(f"Error on link {j}: {e}")

                print("\nFINISHED! Check courselists.txt")

            except Exception as e:
                print("\nLINK ERROR:", e)

    browser.close()
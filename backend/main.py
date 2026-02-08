import time
import undetected_chromedriver as uc

from book import (
    set_station,
    select_class,
    select_date,
    click_search_trains,
    select_class_and_book,
    fill_passenger_details,
    handle_captcha_and_continue,
    handle_payment_selection
)

from login import (
    handle_aadhaar_popup,
    login_irctc
)

KEEP_BROWSER_OPEN = True


def run_booking(booking):
    driver = None

    try:
        options = uc.ChromeOptions()
        options.add_argument("--start-maximized")

        driver = uc.Chrome(version_main=144, options=options)
        driver.get("https://www.irctc.co.in")
        time.sleep(5)

        handle_aadhaar_popup(driver)
        time.sleep(3)

        # Login using DB values
        login_irctc(
            driver,
            booking["irctc_user"],
            booking["irctc_pass"]
        )

        # Set journey details
        set_station(driver, booking["from_station"], "From")
        set_station(driver, booking["to_station"], "To")

        select_class(driver, booking["class_type"])

        # Convert date format
        date_str = booking["journey_date"].strftime("%d/%m/%Y")
        select_date(driver, date_str)

        click_search_trains(driver)

        # ----------------------------
        # OPTIONAL VALUES (SAFE FALLBACKS)
        # ----------------------------

        # Train number (if added later in DB)
        train_number = booking.get("train_number", "12951")

        # Mobile number (if added later)
        mobile_number = booking.get("mobile_number", "9999999999")

        # Berth preference
        berth_pref = booking.get("berth", "LB")

        # ----------------------------
        # Select train
        # ----------------------------

        select_class_and_book(
            driver,
            train_number=train_number,
            class_name=booking["class_type"]
        )

        # ----------------------------
        # Passenger Details
        # ----------------------------

        PASSENGERS = [
            {
                "name": booking["passenger_name"],
                "age": booking["age"],
                "gender": booking["gender"],
                "berth": berth_pref
            }
        ]

        fill_passenger_details(driver, PASSENGERS, mobile_number)

        # ----------------------------
        # CAPTCHA + PAYMENT
        # ----------------------------

        try:
            ok = handle_captcha_and_continue(driver, timeout=180)

            if ok:
                print("Captcha handled. Moving to payment...")

                try:
                    paid = handle_payment_selection(driver, timeout=60)

                    if paid:
                        print("Payment option selected.")
                    else:
                        print("Complete payment manually.")

                except Exception as e:
                    print("Payment selection error:", e)

            else:
                print("Solve captcha manually.")

        except Exception as e:
            print("Captcha error:", e)

        time.sleep(10000)

    except Exception as e:
        print("Booking failed:", e)

    finally:
        if driver:
            if KEEP_BROWSER_OPEN:
                print("Browser kept open.")
            else:
                driver.quit()

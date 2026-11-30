def main() -> None:
    vards = input("Kā tevi sauc? ").strip()
    if not vards:
        vards = "draugs"
    print(f"Sveiki, {vards}! Prieks tevi redzēt!")


if __name__ == "__main__":
    main()

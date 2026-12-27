"""Build every populated gearbox from its native SolidCraft master."""
from action_export_native import main as export_native


def main(**kwargs):
    args = ["--populate"]
    if kwargs.get("style"):
        args.extend(["--style", kwargs["style"]])
    code = export_native(args)
    if code:
        raise SystemExit(code)
    from working_print_projects import main as publish_print_projects
    from gearbox_native.book.readmes import write_index
    publish_print_projects()
    write_index()


if __name__ == "__main__":
    main()
    import working_showcase
    working_showcase.main(render=True)

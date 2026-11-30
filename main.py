
import flet as ft
import flet_permission_handler as fph
from pathlib import Path


def main(page: ft.Page):
    page.title = "مدير الملفات"
    page.rtl = True

    ph = fph.PermissionHandler()
    page.services.append(ph)

    download_path = Path("/storage/emulated/0/Download")

    output = ft.ListView(
        expand=True,
        spacing=8,
    )

    async def show_files(e):
        output.controls.clear()

        status = await ph.request(
            fph.Permission.MANAGE_EXTERNAL_STORAGE
        )

        if status != fph.PermissionStatus.GRANTED:
            output.controls.append(
                ft.Text("لم يتم منح صلاحية الوصول للملفات")
            )
            page.update()
            return

        try:
            files = list(download_path.iterdir())

            if not files:
                output.controls.append(
                    ft.Text("مجلد Downloads فارغ")
                )

            for file in files:
                try:
                    if file.is_dir():
                        info = "مجلد"
                    else:
                        size = file.stat().st_size
                        info = f"{size / 1024:.1f} KB"

                    output.controls.append(
                        ft.ListTile(
                            leading=ft.Icon(
                                ft.Icons.FOLDER
                                if file.is_dir()
                                else ft.Icons.INSERT_DRIVE_FILE
                            ),
                            title=ft.Text(file.name),
                            subtitle=ft.Text(info),
                        )
                    )

                except OSError:
                    continue

        except Exception as ex:
            output.controls.append(
                ft.Text(f"حدث خطأ: {ex}")
            )

        page.update()

    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Text(
                    "مدير الملفات",
                    size=25,
                ),
                ft.Text(
                    "اعرض الملفات الموجودة في Downloads"
                ),
                ft.Button(
                    content="منح الصلاحية وعرض الملفات",
                    on_click=show_files,
                ),
                ft.Divider(),
                output,
            ],
        )
    )


ft.run(main)

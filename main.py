
import flet as ft
import flet_permission_handler as fph


def main(page: ft.Page):

    ph = fph.PermissionHandler()

    async def request_files_permission(e):

        status = await ph.request(
            fph.Permission.MANAGE_EXTERNAL_STORAGE
        )

        if status == fph.PermissionStatus.GRANTED:
            page.add(
                ft.Text("تم منح صلاحية إدارة الملفات")
            )
        else:
            page.add(
                ft.Text("لم يتم منح الصلاحية")
            )

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    "مدير الملفات",
                    size=25,
                ),
                ft.Text(
                    "يحتاج التطبيق إلى صلاحية الوصول للملفات"
                ),
                ft.ElevatedButton(
                    "منح صلاحية الملفات",
                    on_click=request_files_permission,
                ),
            ]
        )
    )


ft.run(main)

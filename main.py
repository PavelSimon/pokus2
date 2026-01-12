import time
from datetime import datetime

def generate_report():
    time.sleep(2)
    return {
        'title': 'Mesačný report',
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'data': [
            {'položka': 'Predaj', 'hodnota': 15420},
            {'položka': 'Náklady', 'hodnota': 8350},
            {'položka': 'Zisk', 'hodnota': 7070},
        ]
    }

def main():
    from nicegui import ui

    report_data = {'current': None}

    def run_report():
        report_data['current'] = generate_report()
        ui.notify('Report vygenerovaný!', type='positive')
        update_content()

    def update_content():
        content_area.clear()
        with content_area:
            if report_data['current'] is None:
                with ui.card().classes('w-full'):
                    ui.label('Žiadny report').classes('text-h5 text-grey')
                    ui.label('Klikni na "Generuj report" pre vytvorenie nového reportu.')
            else:
                r = report_data['current']
                with ui.card().classes('w-full'):
                    ui.label(r['title']).classes('text-h4')
                    ui.label(f"Vytvorený: {r['created_at']}").classes('text-grey')
                    ui.separator()
                    ui.table(
                        columns=[
                            {'name': 'položka', 'label': 'Položka', 'field': 'položka', 'align': 'left'},
                            {'name': 'hodnota', 'label': 'Hodnota (€)', 'field': 'hodnota', 'align': 'right'},
                        ],
                        rows=r['data']
                    ).classes('w-full')

    ui.colors(primary='#4a90a4')

    with ui.header().classes('bg-primary'):
        ui.label('Report Systém').classes('text-h5 text-white')

    with ui.left_drawer(value=True).classes('bg-grey-2') as drawer:
        ui.label('Menu').classes('text-h6 q-mb-md')
        ui.separator()
        ui.button('Generuj report', icon='add_circle', on_click=run_report).classes('w-full q-mb-sm')
        ui.button('Ukáž report', icon='visibility', on_click=update_content).classes('w-full')

    with ui.page_sticky(position='top-left', x_offset=10, y_offset=10):
        ui.button(icon='menu', on_click=lambda: drawer.toggle()).props('flat round dense').classes('lg:hidden')

    content_area = ui.column().classes('w-full p-4')
    update_content()

    ui.run(title='Report Systém')

if __name__ in {"__main__", "__mp_main__"}:
    main()

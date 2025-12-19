from pyscript import display, document


def general_weighted_average(e):
    document.getElementById('student_info').innerHTML = ' '
    document.getElementById('summary').innerHTML = ' '
    document.getElementById('output').innerHTML = ' '
    subjects = ['Potions', 'Transfiguration', 'Charms', 'Herbology', 'History', 'Flying']
    units_subject = (6, 5, 4, 3, 2, 1)

    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    Potions = float(document.getElementById('Potions').value)
    Transfiguration = float(document.getElementById('Transfiguration').value)
    Charms = float(document.getElementById('Charms').value)
    Herbology = float(document.getElementById('Herbology').value)
    History = float(document.getElementById('History').value)
    Flying = float(document.getElementById('Flying').value)

    weighted_sum = (Potions * units_subject[0] + 
           Transfiguration * units_subject[1] + 
           Charms * units_subject[2] + 
           Herbology * units_subject[3] + 
           History * units_subject[4] + 
           Flying * units_subject[6]) 
    gwa = weighted_sum / total_units
    total_units = units_subject[0] + units_subject[1] + units_subject[2] + units_subject[3] + units_subject[4] + units_subject[5]
    gwa = weighted_sum / total_units
    
    summary = f"""{subjects[0]}: {Potions:.0f}
{subjects[1]}: {Transfiguration:.0f}
{subjects[2]}: {Charms:.0f}
{subjects[3]}: {Herbology:.0f}
{subjects[4]}: {History:.0f}
{subjects[5]}: {Flying:.0f}
    """
    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output', )
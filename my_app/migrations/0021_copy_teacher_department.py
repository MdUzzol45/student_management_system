from django.db import migrations


def copy_department(apps, schema_editor):
    Teacher = apps.get_model('my_app', 'Teacher')
    Department = apps.get_model('my_app', 'Department')

    for teacher in Teacher.objects.all():
        old_name = teacher.department

        department = Department.objects.filter(
            name__iexact=old_name
        ).first()

        if department:
            teacher.department_new_id = department.id
            teacher.save()


class Migration(migrations.Migration):

    dependencies = [
        ('my_app', '0020_academicprogram_department_alter_teacher_department'),
    ]

    operations = [
        migrations.RunPython(copy_department),
    ]
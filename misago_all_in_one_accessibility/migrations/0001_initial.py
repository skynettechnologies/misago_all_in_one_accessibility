from django.db import migrations, models
import django.core.validators


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="AllinOneAccessibility",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("aioa_color_code", models.CharField(blank=True, default="420083", help_text="Customize the ADA Widget color (without #). Example: 420083", max_length=50, verbose_name="Hex Color Code")),
                ("enable_widget_icon_position", models.BooleanField(default=False, verbose_name="Enable Precise Widget Icon Positioning")),
                ("to_the_right_px", models.PositiveSmallIntegerField(default=20, help_text="0–250px", validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(250)], verbose_name="Right Offset (px)")),
                ("to_the_right", models.CharField(choices=[("to_the_left", "To the left"), ("to_the_right", "To the right")], default="to_the_left", max_length=50, verbose_name="Horizontal Direction")),
                ("to_the_bottom_px", models.PositiveSmallIntegerField(default=20, help_text="0–250px", validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(250)], verbose_name="Bottom Offset (px)")),
                ("to_the_bottom", models.CharField(choices=[("to_the_bottom", "To the bottom"), ("to_the_top", "To the top")], default="to_the_bottom", max_length=50, verbose_name="Vertical Direction")),
                ("aioa_place", models.CharField(choices=[("top_left", "Top Left"), ("top_center", "Top Center"), ("top_right", "Top Right"), ("middle_left", "Middle Left"), ("middle_right", "Middle Right"), ("bottom_left", "Bottom Left"), ("bottom_center", "Bottom Center"), ("bottom_right", "Bottom Right")], default="bottom_right", max_length=100, verbose_name="Widget Position")),
                ("aioa_size", models.CharField(choices=[("regular", "Regular Size"), ("oversize", "Oversize")], default="oversize", max_length=20, verbose_name="Widget Size")),
                ("aioa_icon_type", models.CharField(choices=[(f"aioa-icon-type-{i}", f"https://www.skynettechnologies.com/sites/default/files/aioa-icon-type-{i}.svg") for i in range(1, 30)], default="aioa-icon-type-1", max_length=50, verbose_name="Icon Type")),
                ("enable_icon_custom_size", models.BooleanField(default=False, verbose_name="Enable Custom Icon Size")),
                ("aioa_size_value", models.PositiveSmallIntegerField(default=50, help_text="20–150px", validators=[django.core.validators.MinValueValidator(20), django.core.validators.MaxValueValidator(150)], verbose_name="Custom Icon Size (px)")),
                ("aioa_icon_size", models.CharField(choices=[("aioa-big-icon", "Big"), ("aioa-medium-icon", "Medium"), ("aioa-default-icon", "Default"), ("aioa-small-icon", "Small"), ("aioa-extra-small-icon", "Extra Small")], default="aioa-default-icon", max_length=50, verbose_name="Desktop Icon Size")),
            ],
            options={
                "verbose_name": "All in One Accessibility",
                "verbose_name_plural": "All in One Accessibility",
            },
        ),
    ]

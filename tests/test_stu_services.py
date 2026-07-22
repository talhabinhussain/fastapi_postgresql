import unittest
from unittest.mock import MagicMock, patch

from services.stu_services import edit_student_field
from models.stu_model import StudentUpdateField


class StudentServiceTests(unittest.TestCase):
    def test_patch_update_does_not_rehash_password_when_not_provided(self):
        session = MagicMock()
        existing_student = MagicMock()
        existing_student.name = "Ali"
        existing_student.password = "already_hashed_password"
        existing_student.email = "ali@example.com"
        existing_student.roll_num = 1
        existing_student.phone_num = "123"

        with (
            patch(
                "services.stu_services.get_stu_with_id", return_value=existing_student
            ),
            patch(
                "services.stu_services.update_stu",
                side_effect=lambda student, _: student,
            ),
        ):
            updated_student = edit_student_field(
                stu_id=1,
                student=StudentUpdateField(name="Updated"),
                session=session,
            )

        self.assertEqual(updated_student, "student Updated was updated ")
        self.assertEqual(existing_student.password, "already_hashed_password")


if __name__ == "__main__":
    unittest.main()

from abc import ABC, abstractmethod


class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, title):
        self.lesson_code = lesson_code
        self.title = title
        self.__duration_minutes = 0

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        self.__title = " ".join(value.split()).upper()

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def add_duration(self, minutes):
        if minutes <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.__duration_minutes += minutes

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    @staticmethod
    def validate_lesson_code(lesson_code):
        if not lesson_code.startswith("LMS") or len(lesson_code) != 10:
            raise ValueError(
                "Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS."
            )

    @classmethod
    def update_base_points(cls, new_points):
        cls.base_completion_points = new_points

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented

        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented

        return self.duration_minutes < other.duration_minutes


class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, title):
        super().__init__(lesson_code, title)

        self.video_quality = "1080p"
        self.view_count = 0

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            + self.duration_minutes * 0.5
        )

    def update_content(self, new_data):
        self.video_quality = new_data

    def play_video(self):
        self.view_count += 1


class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code, title):
        super().__init__(lesson_code, title)

        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            * self.number_of_testcases
            * self.difficulty_multiplier
        )

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code, title):
        VideoLesson.__init__(self, lesson_code, title)

        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def calculate_completion_score(self):
        video_score = (
            self.base_completion_points
            + self.duration_minutes * 0.5
        )

        coding_score = (
            self.base_completion_points
            * self.number_of_testcases
            * self.difficulty_multiplier
        )

        return video_score + coding_score

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data


class AWSS3StorageService:
    def upload_lesson(self, lesson):
        print(
            "[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối tới LMS..."
        )
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn."
        )


class GoogleCloudStorageService:
    def upload_lesson(self, lesson):
        print(
            "[Hệ thống Google Cloud]: Đang khởi tạo luồng băng thông kết nối tới LMS..."
        )
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn."
        )


def sync_to_cloud(cloud_service, lesson):
    try:
        cloud_service.upload_lesson(lesson)

    except AttributeError:
        print(
            "Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông"
        )


lessons = []
current_lesson = None

while True:
    print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
    print("1. Khởi tạo bài học mới")
    print("2. Xem thông tin bài học & MRO")
    print("3. Cập nhật thời lượng & Nội dung")
    print("4. Xem điểm thưởng hoàn thành")
    print("5. Kiểm tra Overloading")
    print("6. Đồng bộ Cloud")
    print("7. Thoát")
    print("===========================================")

    choice = input("Chọn chức năng (1-7): ")

    match choice:

        case "1":
            print("\n1. Video Lesson")
            print("2. Coding Challenge")
            print("3. Hybrid Assessment")

            lesson_type = input("Chọn loại bài học: ")

            lesson_code = input("Nhập mã bài học: ")
            title = input("Nhập tiêu đề bài học: ")

            try:
                BaseLesson.validate_lesson_code(
                    lesson_code
                )

                if lesson_type == "1":
                    lesson = VideoLesson(
                        lesson_code,
                        title
                    )

                elif lesson_type == "2":
                    lesson = CodingChallenge(
                        lesson_code,
                        title
                    )

                elif lesson_type == "3":
                    lesson = HybridAssessment(
                        lesson_code,
                        title
                    )

                else:
                    print("Loại bài học không hợp lệ")
                    continue

                lessons.append(lesson)
                current_lesson = lesson

                print("Khởi tạo thành công!")
                print(
                    "Tiêu đề:",
                    lesson.title
                )

            except ValueError as e:
                print(e)

        case "2":
            if current_lesson is None:
                print("Chưa có bài học.")
                continue

            print("\n--- THÔNG TIN BÀI HỌC ---")
            print(
                "Loại:",
                type(current_lesson).__name__
            )

            print(
                "Nền tảng:",
                current_lesson.platform_name
            )

            print(
                "Mã:",
                current_lesson.lesson_code
            )

            print(
                "Tiêu đề:",
                current_lesson.title
            )

            print(
                "Thời lượng:",
                current_lesson.duration_minutes,
                "phút"
            )

            if isinstance(
                current_lesson,
                (VideoLesson, HybridAssessment)
            ):
                print(
                    "Chất lượng:",
                    current_lesson.video_quality
                )

                print(
                    "Lượt xem:",
                    current_lesson.view_count
                )

            if isinstance(
                current_lesson,
                (CodingChallenge, HybridAssessment)
            ):
                print(
                    "Testcase:",
                    current_lesson.number_of_testcases
                )

            print("\nMRO:")

            for cls in current_lesson.__class__.mro():
                print(cls.__name__)

        case "3":
            if current_lesson is None:
                print("Chưa có bài học.")
                continue

            print("\n1. Tăng lượt xem")
            print("2. Cập nhật testcase")
            print("3. Thêm thời lượng")

            action = input("Chọn: ")

            if action == "1":

                if isinstance(
                    current_lesson,
                    (VideoLesson, HybridAssessment)
                ):
                    current_lesson.play_video()

                    print(
                        "Lượt xem:",
                        current_lesson.view_count
                    )

                else:
                    print(
                        "Chỉ áp dụng cho Video hoặc Hybrid."
                    )

            elif action == "2":

                if isinstance(
                    current_lesson,
                    (CodingChallenge, HybridAssessment)
                ):
                    try:
                        testcase = int(
                            input(
                                "Nhập số testcase mới: "
                            )
                        )

                        current_lesson.update_content(
                            testcase
                        )

                        print(
                            "Cập nhật thành công!"
                        )

                    except ValueError as e:
                        print(e)

                else:
                    print(
                        "Chỉ áp dụng cho Coding hoặc Hybrid."
                    )

            elif action == "3":
                try:
                    minutes = int(
                        input(
                            "Nhập thời lượng thêm: "
                        )
                    )

                    current_lesson.add_duration(
                        minutes
                    )

                    print(
                        "Thời lượng hiện tại:",
                        current_lesson.duration_minutes
                    )

                except ValueError as e:
                    print(e)

        case "4":

            if current_lesson is None:
                print("Chưa có bài học.")
                continue

            score = (
                current_lesson.calculate_completion_score()
            )

            print(
                "\nĐiểm thưởng hoàn thành:",
                score,
                "XP"
            )

        case "5":

            if len(lessons) < 2:
                print(
                    "Cần ít nhất 2 bài học."
                )
                continue

            for i in range(len(lessons)):
                print(
                    f"{i}. {lessons[i].title} - {lessons[i].duration_minutes} phút"
                )

            try:
                index = int(
                    input(
                        "Chọn bài học đối ứng: "
                    )
                )

                other = lessons[index]

                if current_lesson < other:
                    print(
                        "Bài học hiện tại ngắn hơn."
                    )
                else:
                    print(
                        "Bài học hiện tại dài hơn hoặc bằng."
                    )

                print(
                    "Tổng thời lượng:",
                    current_lesson + other,
                    "phút"
                )

            except:
                print(
                    "Lựa chọn không hợp lệ."
                )

        case "6":

            if current_lesson is None:
                print("Chưa có bài học.")
                continue

            print(
                "\n1. AWS S3 Storage"
            )
            print(
                "2. Google Cloud Storage"
            )

            service_choice = input(
                "Chọn dịch vụ: "
            )

            if service_choice == "1":
                service = AWSS3StorageService()

            elif service_choice == "2":
                service = GoogleCloudStorageService()

            else:
                service = object()

            sync_to_cloud(
                service,
                current_lesson
            )

        case "7":
            print(
                "Cảm ơn bạn đã trải nghiệm hệ thống Quản lý Bài học Rikkei Academy LMS Pro!"
            )
            break

        case _:
            print(
                "Lựa chọn không hợp lệ."
            )
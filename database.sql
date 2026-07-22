-- MySQL Database Dump for Excellence Academy (school_management_db)


SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS `subject_scores`;
DROP TABLE IF EXISTS `report_cards`;
DROP TABLE IF EXISTS `faculty_members`;
DROP TABLE IF EXISTS `news_posts`;
DROP TABLE IF EXISTS `announcements`;
DROP TABLE IF EXISTS `admins`;
DROP TABLE IF EXISTS `student_scores`;
SET FOREIGN_KEY_CHECKS = 1;

--
-- Table structure for table `student_scores`
--
CREATE TABLE `student_scores` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `student_name` VARCHAR(150) NOT NULL,
  `student_id` VARCHAR(50) NOT NULL,
  `grade` VARCHAR(50) NOT NULL,
  `subject` VARCHAR(100) NOT NULL,
  `score` VARCHAR(50) NOT NULL,
  `term` VARCHAR(100) NOT NULL,
  `remarks` TEXT DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `ix_student_scores_student_id` (`student_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `student_scores`
INSERT INTO `student_scores` (`id`, `student_name`, `student_id`, `grade`, `subject`, `score`, `term`, `remarks`) VALUES
  (1, 'Aria Montgomery', 'EA-2026-042', 'Grade 12', 'Advanced Robotics & AI', '98%', 'Term 1 2026', 'Exceptional mastery of neural networks and hardware design.'),
  (2, 'Julian Reynolds', 'EA-2026-088', 'Grade 12', 'Physics & Quantum Mechanics', '95%', 'Term 1 2026', 'Outstanding analytical problem-solving skills.'),
  (3, 'ishika', '0929CS241064', '12', 'math', '98', '20', NULL);

--
-- Table structure for table `admins`
--
CREATE TABLE `admins` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `username` VARCHAR(80) NOT NULL,
  `password_hash` VARCHAR(255) NOT NULL,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_admins_username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `admins`
INSERT INTO `admins` (`id`, `username`, `password_hash`, `created_at`) VALUES
  (1, 'admin', 'scrypt:32768:8:1$jQgOVbS1leotbBSh$8ca687c2944270680c9020c9f3c54d04208564013015bea6734137681ec38dad86efae9e68aea6f4d56204c5e4ce40edf91a698b23ff3cdbc654fc57be634b56', '2026-07-21 09:28:37.088545');

--
-- Table structure for table `announcements`
--
CREATE TABLE `announcements` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `title` VARCHAR(200) NOT NULL,
  `message` TEXT NOT NULL,
  `is_active` TINYINT(1) NOT NULL DEFAULT 1,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `expires_at` DATETIME DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `announcements`
INSERT INTO `announcements` (`id`, `title`, `message`, `is_active`, `created_at`, `expires_at`) VALUES
  (1, 'Admissions Open 2026-2027', 'Applications for Academic Year 2026-2027 are officially open. Priority deadline for international & scholarship applicants: December 15, 2026.', 1, '2026-07-21 09:28:37.090545', NULL),
  (2, 'result is outt', 'marksheet download kro sabhi', 1, '2026-07-21 09:42:35.113220', NULL);

--
-- Table structure for table `news_posts`
--
CREATE TABLE `news_posts` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `title` VARCHAR(255) NOT NULL,
  `content` TEXT NOT NULL,
  `image_url` VARCHAR(500) DEFAULT NULL,
  `video_url` VARCHAR(500) DEFAULT NULL,
  `published_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `is_published` TINYINT(1) NOT NULL DEFAULT 1,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `news_posts`
INSERT INTO `news_posts` (`id`, `title`, `content`, `image_url`, `video_url`, `published_at`, `is_published`) VALUES
  (1, 'Excellence Academy Wins International Robotics Championship', 'Our student robotics team \'Aura-X\' secured 1st place at the Global Innovation Summit in Geneva, presenting their solar-powered autonomous environmental sampling rover.', NULL, NULL, '2026-07-21 09:28:37.091557', 1),
  (2, 'kuch nhi h', 'article hee nhi h', '/static/uploads/news/c5adb0a178_ChatGPT_Image_Jul_20_2026_05_50_58_PM.png', '/static/uploads/videos/a67f1d068f_Seamless_transition_school_libra..._202607211113.mp4', '2026-07-21 09:43:07.956007', 1);

--
-- Table structure for table `faculty_members`
--
CREATE TABLE `faculty_members` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(150) NOT NULL,
  `role` VARCHAR(150) NOT NULL,
  `bio` TEXT NOT NULL,
  `photo_url` VARCHAR(500) DEFAULT NULL,
  `department` VARCHAR(100) NOT NULL,
  `display_order` INT NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `faculty_members`
INSERT INTO `faculty_members` (`id`, `name`, `role`, `bio`, `photo_url`, `department`, `display_order`) VALUES
  (1, 'Dr. Eleanor Vance', 'Dean of STEM & Physics', 'Ph.D. Astrophysics (MIT). Former NASA researcher passionate about quantum physics and student observatories.', NULL, 'STEM', 1),
  (2, 'Prof. Marcus Sterling', 'Head of Humanities', 'M.A. Oxford University. Published author encouraging deep Socratic debate and articulate prose.', NULL, 'Humanities', 2),
  (3, 'Maestra Sophia Chen', 'Director of Fine Arts', 'Juilliard School Graduate. Symphony conductor leading our 80-piece student orchestra.', NULL, 'Arts', 3),
  (4, 'Coach David Thorne', 'Athletic Director', 'Former Olympic Pentathlete specializing in high-performance athletic conditioning and character leadership.', NULL, 'Athletics', 4),
  (5, 'mohit', 'Maths\'s teacher', 'i am best professor of mathemetics', '/static/uploads/faculty/8f1ded21f4_WIN_20260707_11_19_07_Pro.jpg', 'Mathemetics', 1);

--
-- Table structure for table `report_cards`
--
CREATE TABLE `report_cards` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `student_name` VARCHAR(150) NOT NULL,
  `roll_number` VARCHAR(50) NOT NULL,
  `grade_class` VARCHAR(50) NOT NULL,
  `term` VARCHAR(100) NOT NULL,
  `date_of_issue` DATE NOT NULL,
  `remarks` TEXT DEFAULT NULL,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `ix_report_cards_roll_number` (`roll_number`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `report_cards`
INSERT INTO `report_cards` (`id`, `student_name`, `roll_number`, `grade_class`, `term`, `date_of_issue`, `remarks`, `created_at`) VALUES
  (1, 'Aria Montgomery', 'EA-2026-042', 'Class 12 (STEM-A)', 'Annual Examination 2025-26', '2026-03-20', 'Outstanding academic excellence throughout the term. Demonstrated exemplary leadership in STEM projects.', '2026-07-21 09:28:37.092559'),
  (2, 'Julian Reynolds', 'EA-2026-088', 'Class 11 (Humanities)', 'Annual Examination 2025-26', '2026-03-20', 'Excellent analytical writing and critical thinking. Consistent performer across all humanities disciplines.', '2026-07-21 09:28:37.093547'),
  (3, 'Test Student', 'TS-100', 'Grade 10', 'Term 1 2026', '2026-07-21', NULL, '2026-07-21 09:29:14.697004'),
  (4, 'ishika', '0929CS241064', '12', 'Annual Examination 2025-26', '2026-07-21', 'well done bachcha', '2026-07-21 09:34:18.236159');

--
-- Table structure for table `subject_scores`
--
CREATE TABLE `subject_scores` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `report_card_id` INT NOT NULL,
  `subject_name` VARCHAR(150) NOT NULL,
  `max_marks` FLOAT NOT NULL DEFAULT 100.0,
  `obtained_marks` FLOAT NOT NULL,
  `grade` VARCHAR(10) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `fk_subject_scores_report_card_id` (`report_card_id`),
  CONSTRAINT `fk_subject_scores_report_card_id` FOREIGN KEY (`report_card_id`) REFERENCES `report_cards` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Dumping data for table `subject_scores`
INSERT INTO `subject_scores` (`id`, `report_card_id`, `subject_name`, `max_marks`, `obtained_marks`, `grade`) VALUES
  (1, 1, 'Physics & Quantum Mechanics', 100.0, 96.0, 'A+'),
  (2, 1, 'Advanced Mathematics & Calculus', 100.0, 98.0, 'A+'),
  (3, 1, 'Robotics & Neural Systems', 100.0, 95.0, 'A+'),
  (4, 1, 'English Literature & Rhetoric', 100.0, 92.0, 'A+'),
  (5, 1, 'Computer Science & Data Structures', 100.0, 99.0, 'A+'),
  (6, 2, 'World History & Philosophy', 100.0, 91.0, 'A+'),
  (7, 2, 'English Literature', 100.0, 88.0, 'A'),
  (8, 2, 'Political Science & Ethics', 100.0, 93.0, 'A+'),
  (9, 2, 'Economics & Global Trade', 100.0, 85.0, 'A'),
  (10, 2, 'Environmental Science', 100.0, 89.0, 'A'),
  (11, 3, 'Mathematics', 100.0, 90.0, 'A+'),
  (12, 3, 'Science', 100.0, 85.0, 'A'),
  (13, 4, 'Physics & Quantum Mechanics', 100.0, 95.0, 'A+'),
  (14, 4, 'Mathematics & Calculus', 100.0, 98.0, 'A+'),
  (15, 4, 'chemistery', 100.0, 87.0, 'A'),
  (16, 4, 'hindi', 100.0, 79.0, 'B+'),
  (17, 4, 'englisj', 100.0, 77.0, 'B+');

-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: localhost    Database: osa_feedback
-- ------------------------------------------------------
-- Server version	8.0.45

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `escalation_log`
--

DROP TABLE IF EXISTS `escalation_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `escalation_log` (
  `escalation_id` int NOT NULL AUTO_INCREMENT,
  `feedback_id` int NOT NULL,
  `email_subject` varchar(255) DEFAULT NULL,
  `email_body` text,
  `status` varchar(20) DEFAULT 'PENDING',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`escalation_id`),
  KEY `feedback_id` (`feedback_id`),
  CONSTRAINT `escalation_log_ibfk_1` FOREIGN KEY (`feedback_id`) REFERENCES `feedback_log` (`feedback_id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `escalation_log`
--

LOCK TABLES `escalation_log` WRITE;
/*!40000 ALTER TABLE `escalation_log` DISABLE KEYS */;
INSERT INTO `escalation_log` VALUES (1,2,'Urgent: Resolution Required for HUNZILA\'s Feedback','Dear Support Team,\n\nClient HUNZILA submitted feedback flagged as NEGATIVE:\n\"IT NOT BETTER TO USE\n\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-24 00:23:46'),(2,4,'Urgent: Resolution Required for AHMED\'s Feedback','Dear Support Team,\n\nClient AHMED submitted feedback flagged as NEGATIVE:\n\"The service was average, nothing particularly good or bad to mention.\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-24 00:27:46'),(3,6,'Urgent: Resolution Required for Test User\'s Feedback','Dear Support Team,\n\nClient Test User submitted feedback flagged as NEGATIVE:\n\"Worst service ever, completely unacceptable!\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-24 00:35:48'),(4,9,'Urgent: Resolution Required for Test User\'s Feedback','Dear Support Team,\n\nClient Test User submitted feedback flagged as NEGATIVE:\n\"Worst service ever, completely unacceptable!\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-24 00:36:31'),(5,14,'Urgent: Resolution Required for Test User\'s Feedback','Dear Support Team,\n\nClient Test User submitted feedback flagged as NEGATIVE:\n\"Worst service ever, completely unacceptable!\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-25 22:54:34'),(6,13,'Urgent: Resolution Required for Test User\'s Feedback','Dear Support Team,\n\nClient Test User submitted feedback flagged as NEGATIVE:\n\"Worst service ever, completely unacceptable!\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-25 22:54:34'),(7,18,'Urgent: Resolution Required for Test User\'s Feedback','Dear Support Team,\n\nClient Test User submitted feedback flagged as NEGATIVE:\n\"Worst service ever, completely unacceptable!\"\n\nPlease reach out within 24 hours to address this concern.\n\n— Automated Escalation System, OSA Client Portal','PENDING','2026-06-25 23:07:18');
/*!40000 ALTER TABLE `escalation_log` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `feedback_log`
--

DROP TABLE IF EXISTS `feedback_log`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `feedback_log` (
  `feedback_id` int NOT NULL AUTO_INCREMENT,
  `client_name` varchar(150) NOT NULL,
  `feedback_text` text NOT NULL,
  `sentiment` varchar(10) DEFAULT NULL,
  `sentiment_score` decimal(4,3) DEFAULT NULL,
  `submitted_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`feedback_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `feedback_log`
--

LOCK TABLES `feedback_log` WRITE;
/*!40000 ALTER TABLE `feedback_log` DISABLE KEYS */;
INSERT INTO `feedback_log` VALUES (1,'UMER','ITS GOOD\n','Positive',0.440,'2026-06-24 00:22:33'),(2,'HUNZILA','IT NOT BETTER TO USE\n','Negative',-0.341,'2026-06-24 00:23:46'),(3,'KHAN','ITS FAIR ','Positive',0.318,'2026-06-24 00:25:51'),(4,'AHMED','The service was average, nothing particularly good or bad to mention.','Negative',-0.750,'2026-06-24 00:27:46'),(5,'Test Client','This is a test feedback entry.','Neutral',0.000,'2026-06-24 00:35:48'),(6,'Test User','Worst service ever, completely unacceptable!','Negative',-0.826,'2026-06-24 00:35:48'),(7,'Happy Client','Everything was perfect, great job!','Positive',0.844,'2026-06-24 00:35:48'),(8,'Test Client','This is a test feedback entry.','Neutral',0.000,'2026-06-24 00:36:31'),(9,'Test User','Worst service ever, completely unacceptable!','Negative',-0.826,'2026-06-24 00:36:31'),(10,'Happy Client','Everything was perfect, great job!','Positive',0.844,'2026-06-24 00:36:31'),(11,'Test Client','This is a test feedback entry.','Neutral',0.000,'2026-06-25 22:54:33'),(12,'Test Client','This is a test feedback entry.','Neutral',0.000,'2026-06-25 22:54:33'),(13,'Test User','Worst service ever, completely unacceptable!','Negative',-0.826,'2026-06-25 22:54:34'),(14,'Test User','Worst service ever, completely unacceptable!','Negative',-0.826,'2026-06-25 22:54:34'),(15,'Happy Client','Everything was perfect, great job!','Positive',0.844,'2026-06-25 22:54:34'),(16,'Happy Client','Everything was perfect, great job!','Positive',0.844,'2026-06-25 22:54:34'),(17,'Test Client','This is a test feedback entry.','Neutral',0.000,'2026-06-25 23:07:18'),(18,'Test User','Worst service ever, completely unacceptable!','Negative',-0.826,'2026-06-25 23:07:18'),(19,'Happy Client','Everything was perfect, great job!','Positive',0.844,'2026-06-25 23:07:18');
/*!40000 ALTER TABLE `feedback_log` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-25 23:41:23

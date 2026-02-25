-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Feb 25, 2026 at 09:35 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dumasokogarden`
--

-- --------------------------------------------------------

--
-- Table structure for table `product_details`
--

CREATE TABLE `product_details` (
  `product_id` int(11) NOT NULL,
  `product_name` varchar(255) NOT NULL,
  `product_description` text DEFAULT NULL,
  `product_cost` int(11) DEFAULT NULL,
  `product_photo` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product_details`
--

INSERT INTO `product_details` (`product_id`, `product_name`, `product_description`, `product_cost`, `product_photo`) VALUES
(1, 'Delamere Yoghurt', 'Strawberry flavor', 150, 'nairobi.webp'),
(2, 'Tuzo Yoghurt', 'Vanilla flavor', 120, 'cairo.webp'),
(3, 'Tuzo Yoghurt', 'Strawberry flavor', 120, 'image2.jpg'),
(4, 'Tuzo Yoghurt', 'chocolate flavor', 120, 'kigali.jpeg'),
(5, 'Tuzo Yoghurt', 'passion flavor', 120, 'furniture2.jpeg'),
(6, 'Delamere Yoghurt', 'Coconut Pineapple flavor', 120, 'lagos.jpeg'),
(7, 'Delamere Yoghurt', 'choco chip flavor', 150, 'Addis Ababa.jpeg');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `username`, `password`, `email`, `phone`) VALUES
(11, 'Mary', '1234', 'mary@gmail.com', '0719876543'),
(12, 'Lily', 'sgyy68', 'lily@gmail.com', '0764753675'),
(13, 'Elsie', 'hyf864', 'elsie@gmail.com', '0765364836'),
(14, 'Fiona', '74u0y75', 'fiona@gmail.com', '0124356789'),
(15, 'Ronald', '7uyr5hg98u', 'ronald@gmail.com', '0774585736'),
(16, 'Jacob', '74y78654', 'jacob@gmail.com', '0756746387'),
(17, 'Stacy', '9ot7yh578', 'stacy@gmail.com', '0745938846'),
(18, 'Lancy', '7y5p79', 'lan@gmail.com', '0767809876'),
(19, 'Dan', '74y8f783', 'dan@gmail.com', '0774684543'),
(20, 'Julie', '47-7yy6t5', 'julie@gmail.com', '0124573644'),
(21, 'Paul', '65tgtft', 'paul@gmail.com', '0176735622'),
(22, 'Gem', 'u89py4u7', 'gem@gmail.com', '0798435678'),
(23, 'Riley', '758y6853', 'riley@gmail.com', '010003907'),
(24, 'Riley', '758y6853', 'riley@gmail.com', '010003907'),
(25, 'David', '4u8gi3ou7', 'david@gmail.com', '0187654386'),
(26, 'Jennie', 'yfi84fyh08', 'jen@gmail.com', '016457562');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `product_details`
--
ALTER TABLE `product_details`
  ADD PRIMARY KEY (`product_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `product_details`
--
ALTER TABLE `product_details`
  MODIFY `product_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

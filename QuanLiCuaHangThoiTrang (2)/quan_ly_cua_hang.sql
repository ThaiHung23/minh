-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Máy chủ: 127.0.0.1:3307
-- Thời gian đã tạo: Th5 08, 2026 lúc 09:14 AM
-- Phiên bản máy phục vụ: 10.4.32-MariaDB
-- Phiên bản PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Cơ sở dữ liệu: `quan_ly_cua_hang`
--

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `categories`
--

CREATE TABLE `categories` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `customers`
--

CREATE TABLE `customers` (
  `id` int(11) NOT NULL,
  `fullname` varchar(255) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `address` text DEFAULT NULL,
  `product_name` varchar(255) DEFAULT NULL,
  `product_price` varchar(255) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `status` varchar(50) DEFAULT 'Hoàn thành'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `customers`
--

INSERT INTO `customers` (`id`, `fullname`, `phone`, `address`, `product_name`, `product_price`, `created_at`, `status`) VALUES
(1, 'Hoàng Quốc Hùng', '0992727364', 'Hà Nội', 'Giay thể thao', '150000.00', '2026-05-04 09:20:22', 'Hoàn thành'),
(2, 'Nguyễn Văn Minh', '023786446', 'Hà Tĩnh', 'giày, Quần jogger nam, Giay thể thao', '1163888.00', '2026-05-04 09:21:22', 'Hoàn thành'),
(3, 'Đinh Thái Hùng', '0988098373', 'Quảng Ninh', 'Giay thể thao', '150000.00', '2026-05-04 09:35:52', 'Hoàn thành'),
(4, 'Lê Việt Anh', '086453737', 'Thanh Hóa', 'Giay thể thao, Áo hoodies, Quần jogger nam', '525000.00', '2026-05-04 09:54:57', 'Hoàn thành'),
(5, 'Nguyễn Văn Hoàn', '0585756444', 'An Giang', 'Giay thể thao', '150000.0', '2026-05-04 10:02:41', 'Hoàn thành'),
(6, 'Minh', '0387286415', 'Thanh Hóa', 'dông ho, áo', '232222.0', '2026-05-06 10:13:49', 'Hoàn thành'),
(7, 'Nguyễn Văn Công', '0387786661', 'Thanh Hoá', 'Đồng hồ Seiko, Đồng hồ HubLot', '550000.0', '2026-05-06 10:19:30', 'Hoàn thành'),
(8, 'Đào Văn Trượng', '084474633', 'Bắc Giang', 'Giay da nam', '340000.0', '2026-05-06 10:32:25', 'Hoàn thành'),
(9, 'Nguyễn Anh Văn', '093836533', 'Đồng Nai', 'Áo phao mùa đông, Quần jogger nam', '625000.0', '2026-05-06 10:44:59', 'Hoàn thành'),
(10, 'Ko tên', '028474633', 'Hà Nam', 'Áo phao mùa đông, Đồng hồ Seiko, Đồng hồ HubLot, Luôn Vui Tươi, Áo hoodies', '1450000.0', '2026-05-06 10:54:02', 'Hoàn thành'),
(11, 'Nguyễn Thị Lan', '0284647624', 'Đồng Nai', 'Áo phao mùa đông', '600000.0', '2026-05-07 02:04:15', 'Hoàn thành'),
(12, 'Hoàng Quốc Bảo', '028363746', 'Thanh Hoá', 'Đồng hồ Seiko', '260000.0', '2026-05-07 03:29:15', 'Hoàn thành'),
(13, 'Huong', '023746464', 'Hà Tĩnh', 'Áo phao mùa đông', '450000.0', '2026-05-07 04:34:46', 'Hoàn thành'),
(14, 'Tùng', '09374635', 'Quảng Bình', 'Đồng hồ Seiko', '260000.0', '2026-05-07 04:44:39', 'Hoàn thành'),
(15, 'Nguyễn Văn Minh', '0384937835', 'Thanh Hóa', 'Áo phao mùa đông, Áo đại bàng', '750000.0', '2026-05-07 04:52:35', 'Hoàn thành');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `orders`
--

CREATE TABLE `orders` (
  `id` int(11) NOT NULL,
  `customer_id` int(11) DEFAULT NULL,
  `total_price` decimal(15,2) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `orders`
--

INSERT INTO `orders` (`id`, `customer_id`, `total_price`, `created_at`) VALUES
(1, 13, 450000.00, '2026-05-07 04:34:46'),
(2, 14, 260000.00, '2026-05-07 04:44:39'),
(3, 15, 750000.00, '2026-05-07 04:52:35');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `order_items`
--

CREATE TABLE `order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) DEFAULT NULL,
  `product_id` int(11) DEFAULT NULL,
  `quantity` int(11) DEFAULT NULL,
  `price` decimal(15,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `products`
--

CREATE TABLE `products` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `price` decimal(15,2) DEFAULT 0.00,
  `quantity` int(11) DEFAULT 0,
  `description` text DEFAULT NULL,
  `image_path` varchar(500) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `category` varchar(100) DEFAULT 'Chưa phân loại',
  `size` varchar(50) DEFAULT 'FreeSize',
  `color` varchar(50) DEFAULT 'Đa màu'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `products`
--

INSERT INTO `products` (`id`, `name`, `price`, `quantity`, `description`, `image_path`, `created_at`, `category`, `size`, `color`) VALUES
(4, 'Áo bomber nam', 500000.00, 111, 'Rất thoáng mát và trẻ trung', 'images\\tải xuống (9).jpg', '2026-04-23 16:21:39', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(5, 'Áo len cao cổ', 400000.00, 112, 'Hiện đại phù hợp với người trẻ', 'images\\images.jpg', '2026-04-23 16:21:39', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(6, 'Áo khoác kaki', 320000.00, 10000, 'Phù hợp với người trẻ', 'images\\images (1).jpg', '2026-04-23 16:21:39', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(7, 'Giay da nam', 340000.00, 1000, 'Phù hợp cho quý ông', 'images\\tải xuống (10).jpg', '2026-04-23 16:31:31', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(8, 'Giay thể thao', 150000.00, 1000, 'Thích hợp với ngươi  vận động', 'images\\tải xuống (11).jpg', '2026-04-23 16:38:10', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(9, 'Quần jogger nam', 125000.00, 12, 'Phù hợp cho nam', 'images\\tải xuống (12).jpg', '2026-04-23 17:13:20', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(16, 'Áo hoodies', 250000.00, 10, 'Thích hợp mặc khi ra đường', 'images\\tải xuống (13).jpg', '2026-05-04 09:53:28', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(17, 'Áo phượng hoàng nhiều màu', 80000.00, 200, 'Đẹp, sang và chất', 'images\\tải xuống (14).jpg', '2026-05-04 10:05:10', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(18, 'Luôn Vui Tươi', 140000.00, 120, 'sang trọng, quý phái', 'images\\tải xuống (15).jpg', '2026-05-04 10:06:02', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(19, 'Áo đại bàng', 200000.00, 130, 'Tung cánh cùng anh em', 'images\\tải xuống (16).jpg', '2026-05-04 10:06:59', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(20, 'Đồng hồ HubLot', 300000.00, 100, 'Thanh Lịch', 'images\\tải xuống (17).jpg', '2026-05-04 10:10:15', 'Chưa phân loại', 'FreeSize', 'Đa màu'),
(22, 'Đồng hồ Seiko', 260000.00, 8, 'Đẳng cấp là mãi mãi', 'images\\tải xuống (18).jpg', '2026-05-04 10:26:51', 'Chưa phân loại', NULL, NULL),
(28, 'Áo phao mùa đông', 550000.00, 1000, 'Mặc rất ấm', 'images\\tải xuống (19).jpg', '2026-05-06 10:39:14', 'Khác', NULL, NULL);

--
-- Chỉ mục cho các bảng đã đổ
--

--
-- Chỉ mục cho bảng `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

--
-- Chỉ mục cho bảng `customers`
--
ALTER TABLE `customers`
  ADD PRIMARY KEY (`id`);

--
-- Chỉ mục cho bảng `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`),
  ADD KEY `customer_id` (`customer_id`);

--
-- Chỉ mục cho bảng `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Chỉ mục cho bảng `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT cho các bảng đã đổ
--

--
-- AUTO_INCREMENT cho bảng `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT cho bảng `customers`
--
ALTER TABLE `customers`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT cho bảng `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT cho bảng `order_items`
--
ALTER TABLE `order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT cho bảng `products`
--
ALTER TABLE `products`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=29;

--
-- Các ràng buộc cho các bảng đã đổ
--

--
-- Các ràng buộc cho bảng `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`customer_id`) REFERENCES `customers` (`id`);

--
-- Các ràng buộc cho bảng `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`),
  ADD CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;

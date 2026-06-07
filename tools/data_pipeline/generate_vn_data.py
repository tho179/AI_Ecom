import pandas as pd
import uuid
import random

categories = {
    "Điện thoại": [
        ("iPhone 15 Pro Max 256GB", "Apple", "Điện thoại iPhone 15 Pro Max cao cấp nhất với chip A17 Pro, camera 48MP zoom quang học 5x, khung titan siêu nhẹ, màn hình Super Retina XDR 6.7 inch. Thiết kế thời thượng, pin trâu.", 34990000),
        ("Samsung Galaxy S24 Ultra", "Samsung", "Galaxy S24 Ultra trang bị Galaxy AI thông minh, khung viền Titanium, camera 200MP siêu nét, bút S-Pen tích hợp và màn hình phẳng hoàn toàn mới.", 33990000),
        ("Xiaomi 14 5G", "Xiaomi", "Điện thoại Xiaomi 14 hợp tác Leica, camera xuất sắc, chip Snapdragon 8 Gen 3 siêu mạnh, sạc siêu tốc 90W. Cầm nắm cực kỳ nhỏ gọn vừa tay.", 22990000),
        ("OPPO Find N3 Flip", "OPPO", "Điện thoại gập dạng vỏ sò, màn hình ngoài lớn dễ thao tác, camera Hasselblad, bản lề gập không nếp gấp. Thiết kế thời trang, nữ tính.", 19990000),
        ("iPhone 13 128GB", "Apple", "Sản phẩm quốc dân của Apple, giá tốt nhất hiện tại. Màn hình OLED 6.1 inch, camera kép 12MP chụp thiếu sáng đỉnh cao, chip A15 Bionic vẫn quá mạnh.", 15990000),
        ("Samsung Galaxy A55 5G", "Samsung", "Smartphone tầm trung với thiết kế vuông vức thời thượng viền kim loại, chống nước IP67, camera chống rung quang học OIS và pin 5000mAh.", 10490000),
        ("Redmi Note 13 Pro", "Xiaomi", "Điện thoại Xiaomi với camera 200MP chống rung OIS, sạc siêu tốc 67W, màn hình 120Hz viền siêu mỏng. Vô địch trong tầm giá.", 7490000),
        ("Vivo V30 5G", "Vivo", "Điện thoại Vivo nổi bật với camera chân dung Aura Light, thiết kế siêu mỏng nhẹ, pin trâu và sạc nhanh.", 13990000),
        ("Realme 11 Pro+", "Realme", "Mặt lưng da sinh thái sang trọng thiết kế bởi cựu thiết kế Gucci, camera 200MP, màn hình cong 120Hz.", 9990000),
        ("iPhone 14 Pro 128GB", "Apple", "Sở hữu Dynamic Island, camera 48MP, Always-On Display. Hiệu năng tuyệt vời với A16 Bionic.", 25990000),
        ("Samsung Galaxy Z Fold 5", "Samsung", "Điện thoại gập cao cấp, mỏng nhẹ hơn bản cũ. Bản lề Flex gập sát hoàn toàn, hỗ trợ đa nhiệm mạnh mẽ như một PC thu nhỏ.", 40990000),
        ("Xiaomi 13T Pro", "Xiaomi", "Cấu hình flagship với Dimensity 9200+, sạc siêu nhanh 120W (đầy pin trong 19 phút), camera Leica chân thực.", 15990000),
        ("Poco X6 Pro", "POCO", "Ông vua hiệu năng tầm trung với chip Dimensity 8300-Ultra, màn hình AMOLED 1.5K 120Hz siêu đẹp để chơi game.", 8490000),
        ("Tecno Pova 5", "Tecno", "Điện thoại giá rẻ cho game thủ, pin khủng 6000mAh, tản nhiệt buồng hơi lớn, thiết kế cơ giáp cực ngầu.", 4290000),
        ("Samsung Galaxy S23 FE", "Samsung", "Phiên bản Fan Edition của S23, camera chất lượng flagship, chống nước IP68, mức giá dễ tiếp cận hơn.", 13490000),
        ("iPhone 11 64GB", "Apple", "Điện thoại giá rẻ nhất của Apple hiện tại, vẫn đáp ứng tốt các nhu cầu cơ bản, pin trâu, iOS mượt mà.", 9990000),
        ("OPPO Reno11 F", "OPPO", "Thiết kế mặt lưng vân nhám tuyệt đẹp, sạc nhanh SuperVOOC 67W, viền màn hình siêu mỏng, tập trung vào camera chân dung.", 8990000),
        ("Honor 90 5G", "Honor", "Màn hình bảo vệ mắt chống nhấp nháy tốt nhất, camera 200MP siêu nét, thiết kế bóng bẩy, nhẹ nhàng.", 10990000),
        ("Asus ROG Phone 8", "Asus", "Điện thoại gaming mạnh nhất thế giới, tản nhiệt chủ động cực tốt, nút trigger chơi game siêu nhạy, thiết kế năm nay đã gọn gàng hơn.", 24990000),
        ("Nokia G22", "Nokia", "Điện thoại giá siêu rẻ, độ bền cao, dễ dàng tự sửa chữa. Pin dùng lên đến 3 ngày.", 3490000),
    ],
    "Laptop": [
        ("MacBook Air M2 8GB 256GB", "Apple", "Laptop mỏng nhẹ, thiết kế mới với tai thỏ, chip M2 mạnh mẽ và mát mẻ, thời lượng pin 18 tiếng, không dùng quạt tản nhiệt.", 24990000),
        ("MacBook Pro 14 inch M3 Pro", "Apple", "Máy trạm di động cho dân sáng tạo, màn hình Mini-LED 120Hz đẹp nhất thế giới, sức mạnh khủng khiếp từ chip M3 Pro.", 49990000),
        ("Dell XPS 15 9530", "Dell", "Laptop Windows cao cấp nhất, viền màn hình siêu mỏng InfinityEdge, vỏ nhôm nguyên khối và sợi carbon, card đồ họa RTX 4050.", 45990000),
        ("Asus ROG Strix G15", "Asus", "Laptop gaming quốc dân, hệ thống tản nhiệt kim loại lỏng, dải đèn LED RGB cực ngầu, màn hình 144Hz, RTX 3050.", 19990000),
        ("Lenovo Legion 5 Pro", "Lenovo", "Laptop gaming xuất sắc nhất tầm giá, tản nhiệt Coldfront 3.0 cực mát, màn hình 16:10 QHD+ 165Hz màu sắc chuẩn.", 32990000),
        ("HP Pavilion 15", "HP", "Laptop văn phòng giá sinh viên, thiết kế sang trọng thanh lịch, loa B&O nghe nhạc hay, Core i5 gen 12.", 14990000),
        ("Acer Nitro 5", "Acer", "Laptop gaming giá cực rẻ, phím LED 4 vùng, hệ thống quạt đôi tản nhiệt tốt, dễ dàng nâng cấp RAM và ổ cứng.", 17990000),
        ("LG Gram 14", "LG", "Laptop nhẹ nhất thế giới chỉ 999g, đạt chuẩn độ bền quân đội MIL-STD-810G, pin dùng cả ngày dài, màn hình tỉ lệ 16:10.", 26990000),
        ("MSI GF63 Thin", "MSI", "Laptop gaming mỏng nhẹ, thiết kế nhôm xước hiện đại, card GTX 1650 đủ chiến game eSport mượt mà, giá cực mềm.", 13490000),
        ("Asus Zenbook 14 OLED", "Asus", "Laptop doanh nhân siêu mỏng nhẹ, màn hình OLED độ phân giải 2.8K siêu rực rỡ, pin khỏe, thiết kế họa tiết độc đáo.", 22990000),
        ("Dell Inspiron 15 3520", "Dell", "Sự lựa chọn bền bỉ cho học sinh sinh viên và dân văn phòng, màn hình 120Hz mượt mà, bàn phím gõ êm.", 12990000),
        ("Gigabyte G5", "Gigabyte", "Mẫu laptop gaming cấu hình cực cao (RTX 4060) nhưng giá lại vô cùng dễ tiếp cận, chiến mượt mọi game AAA.", 23990000),
        ("Huawei MateBook D15", "Huawei", "Thiết kế vỏ nhôm học hỏi từ MacBook, viền siêu mỏng, cảm biến vân tay tích hợp nút nguồn, sạc Type-C tiện lợi.", 11990000),
        ("Lenovo ThinkPad E14", "Lenovo", "Bàn phím gõ sướng nhất thế giới laptop, độ bền huyền thoại, bảo mật cao cấp dành cho doanh nghiệp.", 18990000),
        ("Acer Swift 3", "Acer", "Mỏng, nhẹ, vỏ kim loại nguyên khối, đạt chuẩn Intel Evo đánh thức máy tức thì, pin trên 10 tiếng.", 16990000),
        ("HP Victus 16", "HP", "Dòng gaming mới của HP, thiết kế thanh lịch không hầm hố, màn hình lớn 16.1 inch rộng rãi, tản nhiệt tốt.", 20990000),
        ("Lenovo IdeaPad Slim 5", "Lenovo", "Laptop mỏng nhẹ thời trang, vỏ hợp kim, màn hình OLED đẹp mắt, cấu hình mạnh mẽ với chip Ryzen 7000 series.", 17490000),
        ("Surface Laptop 5", "Microsoft", "Laptop thuần Windows từ Microsoft, màn hình cảm ứng PixelSense tỉ lệ 3:2 hoàn hảo cho công việc, bàn phím Alcantara.", 27990000),
        ("Asus Vivobook 15", "Asus", "Laptop sinh viên, bản lề mở 180 độ, nắp che webcam vật lý bảo mật, trang bị sẵn vi xử lý Intel Core i3 gen 13 mới nhất.", 10490000),
        ("MacBook Pro 13 inch M2", "Apple", "Có TouchBar tiện dụng, quạt tản nhiệt giúp duy trì sức mạnh lâu dài khi render video, pin siêu trâu.", 29990000),
    ],
    "Gia dụng": [
        ("Robot Hút Bụi Roborock S8 Pro Ultra", "Roborock", "Robot hút bụi lau nhà đỉnh cao, tự động giặt giẻ, sấy khô, tự động đổ rác, lực hút siêu mạnh 6000Pa, né vật cản 3D.", 23990000),
        ("Nồi chiên không dầu Philips HD9270", "Philips", "Công nghệ Rapid Air giảm 90% lượng chất béo, dung tích 6.2L chiên gà nguyên con, màn hình cảm ứng 7 chương trình.", 2490000),
        ("Máy lọc không khí Xiaomi Smart Air Purifier 4", "Xiaomi", "Bộ lọc HEPA khử mùi hôi, lọc bụi mịn PM2.5 tới 99.97%. Kết nối app Mi Home, theo dõi chất lượng không khí thời gian thực.", 3290000),
        ("Tủ lạnh Samsung Inverter 380 lít", "Samsung", "Công nghệ làm lạnh kép Twin Cooling Plus, ngăn đông mềm Optimal Fresh Zone bảo quản thịt cá không cần rã đông, tiết kiệm điện.", 8990000),
        ("Máy giặt LG Inverter 9kg cửa trước", "LG", "Động cơ dẫn động trực tiếp AI DD bảo vệ quần áo, công nghệ giặt hơi nước diệt vi khuẩn 99.9%, vận hành cực êm ái.", 7490000),
        ("Máy xay sinh tố Panasonic", "Panasonic", "Lưỡi dao thép không gỉ chữ thập sắc bén, cối thủy tinh chịu lực, cối xay hạt khô đi kèm, an toàn khi sử dụng.", 1190000),
        ("Máy sấy tóc Dyson Supersonic", "Dyson", "Máy sấy tóc cao cấp, động cơ V9 mạnh mẽ giấu ở tay cầm, kiểm soát nhiệt độ thông minh bảo vệ tóc, nhiều phụ kiện nam châm.", 11490000),
        ("Bếp từ đôi Kangaroo", "Kangaroo", "Mặt kính cường lực Schott Ceran nhập khẩu Đức, phím cảm ứng trượt, tính năng Booster đun sôi cực nhanh.", 4990000),
        ("Quạt cây Toshiba", "Toshiba", "Động cơ Inverter vận hành êm ái, gió tự nhiên 1/f Yuragi mát mẻ dễ chịu, 4 chế độ gió và hẹn giờ tắt tiện dụng.", 1690000),
        ("Máy nước nóng trực tiếp Ariston", "Ariston", "Bơm trợ lực siêu êm cho nguồn nước yếu, cầu dao chống giật ELCB an toàn tuyệt đối, hệ thống chống bỏng thông minh.", 2890000),
        ("Máy rửa bát Bosch Serie 6", "Bosch", "Rửa 13 bộ bát đĩa châu Âu, sấy khô Zeolith tiết kiệm năng lượng, công nghệ AquaStop chống rò rỉ nước 100%, chạy siêu êm.", 18990000),
        ("Nồi cơm điện tử Sharp 1.8L", "Sharp", "Ruột nồi hợp kim nhôm phủ chống dính, nhiều chế độ nấu: nấu cháo, súp, làm bánh, giữ ấm tới 12 tiếng không khô cơm.", 990000),
        ("Máy ép chậm Savtm", "Savtm", "Máy ép kiệt bã, giữ lại 95% vitamin trong trái cây, hoạt động êm ái không ồn, giá rẻ dễ tiếp cận cho gia đình.", 690000),
        ("Tivi Sony 4K 55 inch", "Sony", "Smart Tivi, màu sắc rực rỡ chân thực với Triluminos PRO, âm thanh vòm Dolby Atmos, hệ điều hành Google TV dễ dùng.", 13990000),
        ("Điều hòa Daikin Inverter 9000 BTU", "Daikin", "Công nghệ Inverter tiết kiệm điện 50%, làm lạnh nhanh Coanda luồng gió đi dọc trần nhà không phả vào người, phin lọc Enzyme Blue diệt khuẩn.", 9490000),
        ("Lò vi sóng Sharp 20L", "Sharp", "Điều khiển cơ dễ vặn, có rã đông theo trọng lượng, hâm nóng cực nhanh, kiểu dáng nhỏ gọn thiết kế sang trọng.", 1290000),
        ("Cây nước nóng lạnh Sunhouse", "Sunhouse", "Làm lạnh sâu bằng Block, vòi khóa an toàn cho trẻ em, có ngăn mát bên dưới để bảo quản trái cây, nước hoa quả.", 2590000),
        ("Bàn ủi hơi nước đứng Philips", "Philips", "Ủi đồ nhanh chóng khi quần áo đang treo, hơi nước mạnh diệt khuẩn, an toàn cho mọi loại vải kể cả lụa tơ tằm.", 1890000),
        ("Quạt điều hòa Daikiosan", "Daikiosan", "Làm mát bằng hơi nước, khay đá khô đi kèm giảm nhiệt độ sâu hơn, tấm làm mát bằng gỗ sồi khử mùi tốt.", 2790000),
        ("Máy hút bụi cầm tay Dyson V15 Detect", "Dyson", "Đèn tia laser soi rõ bụi bẩn siêu nhỏ trên sàn nhà, lực hút cực khủng, màn hình LCD hiển thị lượng bụi hút được.", 19990000),
    ],
    "Thời trang & Mỹ phẩm": [
        ("Kem chống nắng La Roche-Posay Anthelios", "La Roche-Posay", "Kem chống nắng kiểm soát dầu hiệu quả, SPF50+ chống tia UVA/UVB tối đa, không nhờn rít, phù hợp da mụn và da nhạy cảm.", 450000),
        ("Giày Sneaker Nike Air Force 1", "Nike", "Biểu tượng thời trang đường phố, da trắng cao cấp dễ phối đồ, đế đệm Air êm ái thoải mái khi đi lại cả ngày.", 2690000),
        ("Nước tẩy trang Bioderma Sensibio H2O", "Bioderma", "Tẩy trang dạng nước số 1 thế giới, làm sạch sâu lớp trang điểm mà không gây khô da, dịu nhẹ cho da nhạy cảm nhất.", 490000),
        ("Giày chạy bộ Adidas Ultraboost Light", "Adidas", "Đệm boost nhẹ nhất từ trước đến nay, trả lực siêu việt, thiết kế thân giày Primeknit ôm sát chân thoáng khí.", 3890000),
        ("Serum phục hồi da Estée Lauder Advanced Night Repair", "Estée Lauder", "Tinh chất phục hồi chống lão hóa huyền thoại, làm mờ nếp nhăn, cấp ẩm sâu, mang lại làn da rạng rỡ vào mỗi buổi sáng.", 2200000),
        ("Son môi MAC Matte Lipstick - Ruby Woo", "MAC", "Màu son đỏ huyền thoại hợp với mọi tông da, chất son lì siêu mịn không lộ vân môi, độ bám màu lên đến 8 tiếng.", 550000),
        ("Áo khoác gió Uniqlo UV Cut", "Uniqlo", "Áo khoác chống nắng công nghệ UV Cut chặn 90% tia UV, siêu mỏng nhẹ, có thể gấp gọn bỏ vào túi vô cùng tiện lợi.", 699000),
        ("Túi xách nữ Charles & Keith", "Charles & Keith", "Túi xách dáng công sở thanh lịch, da PU cao cấp, form cứng cáp, quai xách kết hợp dây đeo chéo đa năng.", 1450000),
        ("Kem dưỡng ẩm Neutrogena Hydro Boost", "Neutrogena", "Chất gel mỏng nhẹ thấm ngay lập tức, chứa Hyaluronic Acid cấp nước liên tục cho da căng mướt suốt 48h.", 350000),
        ("Nước hoa nam Dior Sauvage EDT", "Dior", "Hương thơm nam tính, hoang dã và đầy cuốn hút với tiêu cay, cam Bergamot và gỗ tuyết tùng. Lưu hương cực tốt.", 2850000),
        ("Nước hoa nữ Chanel Coco Mademoiselle", "Chanel", "Mùi hương của sự sang trọng, hiện đại và quyến rũ. Gợi cảm với hoắc hương, cỏ hương bài và hoa hồng.", 3500000),
        ("Đồng hồ nam Casio G-Shock", "Casio", "Đồng hồ thể thao chống sốc cực tốt, chống nước 200m, thiết kế hầm hố, có đèn LED và tính năng bấm giờ.", 2100000),
        ("Áo thun nam Cotton Compact Coolmate", "Coolmate", "Áo thun cơ bản với chất liệu cotton compact co giãn 4 chiều, chống nhăn, thấm hút mồ hôi tốt, form vừa vặn.", 199000),
        ("Giày cao gót Zara", "Zara", "Giày cao gót mũi nhọn gót mảnh 7cm, chất liệu da lộn thanh lịch, đi làm hay đi tiệc đều tôn dáng hoàn hảo.", 1290000),
        ("Sữa rửa mặt Cerave Hydrating Cleanser", "Cerave", "Sữa rửa mặt cung cấp độ ẩm với Ceramides, khôi phục hàng rào bảo vệ da, pH chuẩn 5.5 dịu nhẹ tuyệt đối.", 380000),
        ("Balo laptop nam nữ Xiaomi", "Xiaomi", "Balo đô thị thiết kế tối giản, chất vải chống thấm nước, có ngăn chống sốc riêng cho laptop 15.6 inch, sức chứa lớn.", 450000),
        ("Dầu gội bưởi Cocoon giảm rụng tóc", "Cocoon", "Chiết xuất từ vỏ bưởi Việt Nam, không chứa sulfate, giúp kích thích mọc tóc, làm giảm gãy rụng và nuôi dưỡng da đầu.", 225000),
        ("Kính mát nam Ray-Ban Aviator", "Ray-Ban", "Kính phi công huyền thoại, tròng kính polarized chống lóa bảo vệ mắt tuyệt đối, gọng kim loại nhẹ mạ vàng sang trọng.", 4200000),
        ("Váy đầm hoa nhí vintage FM Style", "FM Style", "Đầm hoa cổ vuông tay phồng phong cách Hàn Quốc, chất voan tơ mềm mại có lớp lót, mặc mát và cực kỳ tôn dáng.", 350000),
        ("Tẩy tế bào chết hóa học Paula's Choice 2% BHA", "Paula's Choice", "Sản phẩm thần thánh đẩy mụn ẩn, thu nhỏ lỗ chân lông, làm sạch sâu dầu thừa với BHA 2%, da sáng mịn sau 4 tuần.", 890000),
    ],
    "Phụ kiện Công nghệ": [
        ("Tai nghe AirPods Pro 2", "Apple", "Chống ồn chủ động (ANC) tốt gấp đôi thế hệ trước, âm thanh không gian Spatial Audio cực định, pin 6h liên tục.", 5990000),
        ("Sạc dự phòng Anker 10000mAh", "Anker", "Sạc dự phòng kích thước siêu nhỏ bằng thẻ ATM, hỗ trợ sạc nhanh PD 20W cho iPhone, lõi pin an toàn chống cháy nổ.", 650000),
        ("Chuột không dây Logitech MX Master 3S", "Logitech", "Chuột văn phòng tốt nhất thế giới, click chuột siêu êm không tiếng ồn, cuộn nam châm 1000 dòng/giây, form công thái học.", 2350000),
        ("Bàn phím cơ Keychron K8 Pro", "Keychron", "Bàn phím cơ không dây layout TKL, keycap PBT siêu bền, foam tiêu âm gõ cực đầm và êm, hỗ trợ hot-swap.", 2290000),
        ("Loa Bluetooth Marshall Emberton 2", "Marshall", "Loa di động phong cách retro cổ điển, âm thanh 360 độ mạnh mẽ, chống nước IP67, pin nghe nhạc liên tục 30 tiếng.", 3990000),
        ("Đồng hồ thông minh Apple Watch Series 9", "Apple", "Màn hình sáng 2000 nits, chip S9 cực mạnh, thao tác Double Tap chụm ngón tay ảo diệu, theo dõi sức khỏe toàn diện.", 9990000),
        ("Ốp lưng iPhone 15 Pro Max Spigen", "Spigen", "Ốp lưng chống sốc công nghệ đệm khí Air Cushion đạt chuẩn quân đội Mỹ, mặt lưng trong suốt không ố vàng.", 590000),
        ("Củ sạc Baseus GaN5 Pro 65W", "Baseus", "Củ sạc công nghệ GaN thế hệ 5 siêu nhỏ gọn, 3 cổng sạc (2 Type C, 1 USB A) sạc cùng lúc laptop và điện thoại.", 790000),
        ("Tai nghe chụp tai Sony WH-1000XM5", "Sony", "Vua chống ồn hiện nay, âm thanh Hi-Res tuyệt hảo, thiết kế mới thanh thoát ôm tai cực êm, pin dùng 30 tiếng.", 6990000),
        ("Webcam Logitech C920e", "Logitech", "Webcam chuẩn Full HD 1080p, micro kép lọc tạp âm, ống kính thủy tinh lấy nét tự động, hoàn hảo cho họp trực tuyến.", 1850000),
        ("Dây cáp sạc Belkin Type-C to Lightning", "Belkin", "Cáp sạc siêu bền bọc dù Kevlar, chứng nhận MFi từ Apple, chịu được 30.000 lần uốn cong, sạc nhanh 50% trong 30 phút.", 450000),
        ("Bút cảm ứng Apple Pencil 2", "Apple", "Bút cảm ứng chính xác tuyệt đối không độ trễ, gắn sạc nam châm bên hông iPad tiện dụng, có tính năng chạm hai lần.", 3190000),
        ("Giá đỡ điện thoại/tablet Ugreen bằng nhôm", "Ugreen", "Khung nhôm nguyên khối chắc chắn, gấp gọn tiện lợi, đệm silicon chống trượt, tùy chỉnh góc nhìn linh hoạt.", 290000),
        ("USB Kingston DataTraveler 64GB", "Kingston", "USB chuẩn 3.2 Gen 1 tốc độ cao, thiết kế nguyên khối nhỏ gọn có vòng đeo chìa khóa, độ bền lưu trữ cao.", 120000),
        ("Hub chuyển đổi Type-C Ugreen 6 in 1", "Ugreen", "Hub mở rộng cổng kết nối cho MacBook/Laptop, tích hợp cổng HDMI 4K, 3 cổng USB 3.0, khe đọc thẻ nhớ SD/TF.", 690000),
        ("Vòng đeo tay thông minh Xiaomi Mi Band 8", "Xiaomi", "Màn hình AMOLED tần số quét 60Hz siêu mượt, khung viền kim loại, theo dõi 150 môn thể thao, pin 16 ngày.", 890000),
        ("Ổ cứng di động SSD Samsung T7 Shield 1TB", "Samsung", "Ổ SSD chống nước, chống bụi IP65, bọc cao su chống sốc rơi từ 3 mét, tốc độ đọc ghi siêu nhanh lên tới 1050MB/s.", 2590000),
        ("Tay cầm chơi game Xbox Wireless Controller", "Microsoft", "Tay cầm gaming tốt nhất cho PC và Xbox, cảm giác bấm êm ái, bám tay với bề mặt nhám, tương thích nhiều thiết bị.", 1590000),
        ("Gimbal chống rung DJI Osmo Mobile 6", "DJI", "Gimbal điện thoại ngàm nam châm tháo lắp nhanh, tích hợp gậy kéo dài, tính năng ActiveTrack 5.0 bám sát chủ thể mượt mà.", 3490000),
        ("Micro thu âm không dây Rode Wireless GO II", "Rode", "Hệ thống micro thu âm đôi không dây chuyên nghiệp, tầm hoạt động 200m, lọc gió đi kèm, thu âm rõ nét cho quay Vlog/TikTok.", 7290000),
    ]
}

product_records = []
review_records = []

for category, products in categories.items():
    for name, brand, desc, price in products:
        prod_id = str(uuid.uuid4())
        # Add to products
        product_records.append({
            "product_id": prod_id,
            "title": name,
            "brand": brand,
            "description": desc,
            "price": price,
            "category": category
        })
        
        # Create 1 or 2 fake reviews for each product
        num_reviews = random.choice([1, 2])
        for i in range(num_reviews):
            rating = random.choice([4, 5, 5, 5]) # mostly positive
            review_titles = {
                5: ["Rất tuyệt vời", "Đúng như mong đợi", "Giao hàng nhanh, đóng gói kỹ", "Chất lượng cực tốt", "Rất đáng tiền"],
                4: ["Sản phẩm tốt", "Khá ổn, dùng tốt", "Tạm được", "Hàng ok nhưng giao hơi lâu", "Khá tốt trong tầm giá"]
            }
            review_bodies = {
                5: ["Sản phẩm chính hãng, dùng rất mượt và sướng.", "Shop gói hàng cẩn thận, sẽ ủng hộ thêm.", "Đã mua lần 2, chất lượng không có gì để chê.", "Rất đẹp và xịn xò, cực kỳ thích."],
                4: ["Sản phẩm dùng tốt, nhưng hướng dẫn sử dụng hơi sơ sài.", "Hàng giao hơi chậm do vận chuyển, chất lượng ok.", "Cũng được, phù hợp với giá tiền bỏ ra.", "Xài ổn, để xem một thời gian nữa có bền không."]
            }
            review_records.append({
                "review_id": str(uuid.uuid4()),
                "product_id": prod_id,
                "user_id": f"user_{random.randint(100, 999)}",
                "rating": rating,
                "title": random.choice(review_titles[rating]),
                "body": random.choice(review_bodies[rating])
            })

df_products = pd.DataFrame(product_records)
df_reviews = pd.DataFrame(review_records)

df_products.to_csv("products_vn.csv", index=False)
df_reviews.to_csv("reviews_vn.csv", index=False)

print(f"Generated {len(df_products)} products and {len(df_reviews)} reviews.")

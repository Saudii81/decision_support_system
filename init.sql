CREATE DATABASE IF NOT EXISTS dss_manufacturing;
CREATE USER IF NOT EXISTS 'dss_user'@'%' IDENTIFIED BY 'dss_password';
GRANT ALL PRIVILEGES ON dss_manufacturing.* TO 'dss_user'@'%';
FLUSH PRIVILEGES;

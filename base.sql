-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema mydb
-- -----------------------------------------------------
-- -----------------------------------------------------
-- Schema esquema_t
-- -----------------------------------------------------
DROP SCHEMA IF EXISTS `esquema_t` ;

-- -----------------------------------------------------
-- Schema esquema_t
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `esquema_t` DEFAULT CHARACTER SET utf8mb3 ;
USE `esquema_t` ;

-- -----------------------------------------------------
-- Table `esquema_t`.`usuarios`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `esquema_t`.`usuarios` ;

CREATE TABLE IF NOT EXISTS `esquema_t`.`usuarios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre` VARCHAR(70) NOT NULL,
  `apellido` VARCHAR(70) NOT NULL,
  `email` VARCHAR(45) NOT NULL,
  `password` VARCHAR(255) NULL DEFAULT NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 8
DEFAULT CHARACTER SET = utf8mb3;


-- -----------------------------------------------------
-- Table `esquema_t`.`asesorias`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `esquema_t`.`asesorias` ;

CREATE TABLE IF NOT EXISTS `esquema_t`.`asesorias` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `tema` VARCHAR(45) NOT NULL,
  `fecha` DATE NULL DEFAULT NULL,
  `duracion` INT NOT NULL,
  `nota` VARCHAR(50) NOT NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `usuario_id` INT NOT NULL,
  `tutor_id` INT NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `tutor_id` (`tutor_id` ASC) VISIBLE,
  CONSTRAINT `asesorias_ibfk_1`
    FOREIGN KEY (`tutor_id`)
    REFERENCES `esquema_t`.`usuarios` (`id`))
ENGINE = InnoDB
AUTO_INCREMENT = 16
DEFAULT CHARACTER SET = utf8mb3;


-- -----------------------------------------------------
-- Table `esquema_t`.`tutor`
-- -----------------------------------------------------
DROP TABLE IF EXISTS `esquema_t`.`tutor` ;

CREATE TABLE IF NOT EXISTS `esquema_t`.`tutor` (
  `usuario_id` INT NOT NULL,
  `asesoria_id` INT NOT NULL,
  PRIMARY KEY (`usuario_id`, `asesoria_id`),
  INDEX `fk_usuario_has_asesoria_asesoria1_idx` (`asesoria_id` ASC) VISIBLE,
  INDEX `fk_usuario_has_asesoria_usuario_idx` (`usuario_id` ASC) VISIBLE,
  CONSTRAINT `fk_usuario_has_asesoria_asesoria1`
    FOREIGN KEY (`asesoria_id`)
    REFERENCES `esquema_t`.`asesorias` (`id`),
  CONSTRAINT `fk_usuario_has_asesoria_usuario`
    FOREIGN KEY (`usuario_id`)
    REFERENCES `esquema_t`.`usuarios` (`id`))
ENGINE = InnoDB
DEFAULT CHARACTER SET = utf8mb3;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;

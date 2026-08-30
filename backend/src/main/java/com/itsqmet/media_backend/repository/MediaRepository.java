package com.itsqmet.media_backend.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import com.itsqmet.media_backend.model.Media;

public interface MediaRepository extends JpaRepository<Media, Long> {

}
